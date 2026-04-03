from rest_framework import viewsets, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from django_filters.rest_framework import DjangoFilterBackend
from .models import User, FinancialRecord
from .serializers import UserSerializer, FinancialRecordSerializer
from .permissions import IsAdminUserRole, RecordAccessPolicy, CanViewDashboard

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUserRole] 

class FinancialRecordViewSet(viewsets.ModelViewSet):
    serializer_class = FinancialRecordSerializer
    permission_classes = [RecordAccessPolicy]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['transaction_type', 'category', 'date']
    search_fields = ['description', 'category']
    ordering_fields = ['date', 'amount']
    ordering = ['-date']

    def get_queryset(self):
        return FinancialRecord.objects.filter(is_deleted=False)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()

class DashboardSummaryView(APIView):
    permission_classes = [CanViewDashboard]

    def get(self, request):
        records = FinancialRecord.objects.filter(is_deleted=False)
        total_income = records.filter(transaction_type='INCOME').aggregate(Sum('amount'))['amount__sum'] or 0
        total_expense = records.filter(transaction_type='EXPENSE').aggregate(Sum('amount'))['amount__sum'] or 0
        net_balance = total_income - total_expense
        
        expenses_by_category = records.filter(transaction_type='EXPENSE')\
            .values('category').annotate(total=Sum('amount')).order_by('-total')
            
        recent_records = records.order_by('-date', '-created_at')[:5]
        recent_activity = FinancialRecordSerializer(recent_records, many=True).data

        return Response({
            "summary": {"total_income": total_income, "total_expense": total_expense, "net_balance": net_balance},
            "category_wise_expenses": expenses_by_category,
            "recent_activity": recent_activity
        })