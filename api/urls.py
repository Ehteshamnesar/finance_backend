from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, FinancialRecordViewSet, DashboardSummaryView

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'records', FinancialRecordViewSet, basename='record')

urlpatterns = [
    path('dashboard/summary/', DashboardSummaryView.as_view(), name='dashboard-summary'),
    path('', include(router.urls)),
]