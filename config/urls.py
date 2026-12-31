from django.contrib import admin
from django.urls import include, path
from app import views as app_views

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', app_views.index, name='index'),
    path('dashboard', app_views.dashboard, name='dashboard'),

    # path('invoices/', app_views.invoice, name='invoice'),

    path('expenses/', app_views.expenses, name='expenses'),
    path('expense_detail/', app_views.expense_detail, name='expense_detail'),
    path('employee_claims/', app_views.employee_claims, name='employee_claims'),
    path('employee_claims/new/', app_views.create_claim, name='create_claim'),    
    path('approval_queue/', app_views.approval_queue, name='approval_queue'),
    path('expense_policies/', app_views.expense_policies, name='expense_policies'),


    path('gst/', app_views.gst, name='gst'),
    path('tds/', app_views.tds, name='tds'),
    path('tax_reports/', app_views.tax_reports, name='tax_reports'),
    path('tax_settings/', app_views.tax_settings, name='tax_settings'),

    path('budgets/', app_views.budgets, name='budgets'),
    path('forecasting/', app_views.forecasting, name='forecasting'),
    path('variance-analysis/', app_views.variance_analysis, name='variance_analysis'),

    path('approvals/', app_views.approvals, name='approvals'),
    path('companies/', app_views.companies, name='companies'),





]
