from django.contrib import admin
from django.urls import include, path
from app import views as app_views

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', app_views.index, name='index'),
    path('branch-login/', app_views.branch_login, name='branch_login'),
    path('branch-logout/', app_views.branch_logout, name='branch_logout'),
    path('dashboard', app_views.dashboard, name='dashboard'),


    path('accounting/accounts', app_views.accounts, name='accounts'),
    path('accounting/accounts/<int:account_id>', app_views.account_detail, name='account_detail'),
    path('accounting/accounts/<int:account_id>/edit', app_views.edit_account, name='edit_account'),
    path('accounting/accounts/<int:account_id>/statement', app_views.account_statement, name='account_statement'),

    path('accounting/journal', app_views.journal_entries, name='journal_entries'),
    path('accounting/journal/<int:journal_id>', app_views.journal_detail, name='journal_detail'),
    path('accounting/journal/create', app_views.create_journal, name='create_journal'),
    path('accounting/journal/<int:journal_id>/edit', app_views.create_journal, name='edit_journal'),
    
    path('accounting/ledger',app_views.ledger,name='ledger'),
    path('accounting/trial-balance',app_views.trial_balance,name='trial_balance'),
    path('accounting/reconciliation', app_views.reconciliation, name='reconciliation'),

    path('invoices/sales', app_views.sales_invoices, name='sales_invoices'),
    path('invoices/create', app_views.create_sales_invoice, name='create_sales_invoice'),
    path('invoices/<int:invoice_id>/', app_views.invoice_detail, name='invoice_detail'),
    path('invoices/<int:invoice_id>/edit', app_views.edit_sales_invoice, name='edit_sales_invoice'),

    path('purchase-invoices/', app_views.purchase_invoices, name='purchase_invoices'),

    path('credit-notes/', app_views.credit_notes, name='credit_notes'),
    path('debit-notes/', app_views.debit_notes, name='debit_notes'),
    path('proforma/', app_views.proforma, name='proforma'),
    path('recurring-invoices/', app_views.recurring_invoices, name='recurring_invoices'),

    path('banking/accounts', app_views.bank_accounts, name='bank_accounts'),
    path('banking/accounts/create', app_views.create_bank_account, name='create_bank_account'),
    path('banking/accounts/<int:account_id>/edit', app_views.edit_bank_account, name='edit_bank_account'),
    path('banking/accounts/<int:account_id>', app_views.bank_account_detail, name='bank_account_detail'),
    path('banking/transactions', app_views.banking_transactions, name='banking_transactions'),
    path('banking/reconciliation', app_views.banking_reconciliation, name='banking_reconciliation'),
    path('banking/transfers', app_views.banking_transfers, name='banking_transfers'),

    path('customers/', app_views.customers, name='customers'),
    path('customers/add/', app_views.add_customer, name='add_customer'),
    path('customers/<int:customer_id>/', app_views.customer_details, name='customer_details'),
    path('customers/<int:customer_id>/edit/', app_views.edit_customer, name='edit_customer'),
    path('customers/<int:customer_id>/delete/', app_views.delete_customer, name='delete_customer'),
    path('customers/outstanding/', app_views.customer_outstanding, name='customer_outstanding'),

    path('vendors', app_views.vendors, name='vendors'),
    path('vendors/<int:vendor_id>', app_views.vendor_details, name='vendor_details'),
    path('vendors/<int:vendor_id>/edit', app_views.edit_vendor, name='edit_vendor'),

    path('vendors/purchase-orders', app_views.vendor_purchase_orders, name='vendor_purchase_orders'),
    path('vendors/purchase-orders/create', app_views.create_purchase_order, name='create_purchase_order'),
    path('vendors/payments', app_views.vendor_payments, name='vendor_payments'),

    path('reports', app_views.reports, name='reports'),
    path('reports/pnl', app_views.profit_loss_report, name='profit_loss_report'),
    path('reports/balance-sheet', app_views.balance_sheet, name='balance_sheet'),
    path('reports/cash-flow', app_views.cash_flow_report, name='cash_flow_report'),
    path('reports/financial', app_views.financial_reports, name='financial_reports'),

    path('ai', app_views.ai_page, name='ai_page'),

    path('settings', app_views.settings_page, name='settings_page'),
    path('settings/users', app_views.settings_users, name='settings_users'),
    path('settings/permissions', app_views.settings_permissions, name='settings_permissions'),
    path('settings/notifications', app_views.settings_notifications, name='settings_notifications'),
    path('settings/audit', app_views.settings_audit, name='settings_audit'),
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
    path('budget/<int:budget_id>', app_views.budget_detail, name='budget_detail'),
    path('forecasting/', app_views.forecasting, name='forecasting'),
    path('variance-analysis/', app_views.variance_analysis, name='variance_analysis'),

    path('approvals/', app_views.approvals, name='approvals'),
    path('companies/', app_views.companies, name='companies'),

    path('profile/', app_views.my_profile, name='my_profile'),
    path('help/', app_views.help_support, name='help_support'),

]
