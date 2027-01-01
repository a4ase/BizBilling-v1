from django.shortcuts import render

def index(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'index.html',{'saved_message':saved_message})

def dashboard(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'dashboard.html',{'saved_message':saved_message})

def accounts(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'acounts.html',{'saved_message':saved_message})

def account_detail(request, account_id):
    return render(request, 'account_detail.html', {'account_id': account_id})

def edit_account(request, account_id):
    return render(request, 'edit_account.html', {'account_id': account_id})

def account_statement(request, account_id):
    return render(request, 'account_statement.html', {'account_id': account_id})
def journal_entries(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'journal_entries.html', {'saved_message': saved_message})

def journal_detail(request, journal_id):
    return render(request, 'journal_detail.html', {
        'journal_id': journal_id,
        'status': 'Draft'
    })

def create_journal(request, journal_id=None):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'create_journal.html', {
        'saved_message': saved_message,
        'journal_id': journal_id
    })

def ledger(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'ledger.html',{'saved_message':saved_message})

def trial_balance(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'trial_balance.html',{'saved_message':saved_message})

def reconciliation(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'reconciliation.html',{'saved_message':saved_message})

def sales_invoices(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'sales_invoices.html', {'saved_message': saved_message})
def create_sales_invoice(request):
    saved_message = request.session.pop('saved_message', None)
    invoice_mode = request.GET.get('type', 'tax_invoice')

    allowed_types = [
        'tax_invoice', 'sales_invoice', 'purchase_bill',
        'credit_note', 'proforma', 'recurring'
    ]

    if invoice_mode not in allowed_types:
        invoice_mode = 'tax_invoice'

    return render(request, 'create_invoice.html', {
        'saved_message': saved_message,
        'invoice_mode': invoice_mode
    })

def invoice_detail(request, invoice_id):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'invoice_detail.html', {
        'saved_message': saved_message,
        'invoice_id': invoice_id,
        'invoice_mode': request.GET.get('type', 'sales_invoice')
    })

def edit_sales_invoice(request, invoice_id):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'edit_sales_invoice.html', {
        'saved_message': saved_message,
        'invoice_id': invoice_id,
        'invoice_mode': request.GET.get('type', 'sales_invoice')
    })

def purchase_invoices(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'purchase_invoices.html', {'saved_message': saved_message})

def create_purchase_invoice(request):
    return render(request, 'create_invoice.html', {'invoice_mode': 'purchase'})

def credit_notes(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'credit_notes.html', {'saved_message': saved_message})

def debit_notes(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'debit_notes.html', {'saved_message': saved_message})

def proforma(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'proforma.html', {'saved_message': saved_message})

def recurring_invoices(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'recurring_invoices.html', {'saved_message': saved_message})

def bank_accounts(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'bank_accounts.html', {'saved_message': saved_message})

def create_bank_account(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'create_bank_account.html', {'saved_message': saved_message})

def edit_bank_account(request, account_id):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'edit_bank_account.html', {
        'saved_message': saved_message,
        'account_id': account_id
    })

def bank_account_detail(request, account_id):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'bank_account_detail.html', {
        'saved_message': saved_message,
        'account_id': account_id
    })

def banking_transactions(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'banking_transactions.html', {'saved_message': saved_message})


def banking_reconciliation(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'banking_reconciliation.html', {'saved_message': saved_message})

def banking_transfers(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'banking_transfers.html', {'saved_message': saved_message})

def customers(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'customers.html', {'saved_message': saved_message})
def customer_details(request, customer_id):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'customer_details.html', {
        'saved_message': saved_message,
        'customer_id': customer_id,
        'account_id': customer_id
    })
def edit_customer(request, customer_id):
    return render(request, 'edit_customer.html', {'customer_id': customer_id})

def customer_outstanding(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'customer_outstanding.html', {'saved_message': saved_message})

def vendors(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'vendors.html', {'saved_message': saved_message})


def vendor_details(request, vendor_id):
    return render(request, 'vendor_details.html', {'vendor_id': vendor_id})

def edit_vendor(request, vendor_id):
    return render(request, 'edit_vendor.html', {'vendor_id': vendor_id})

def vendor_purchase_orders(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'vendor_purchase_orders.html', {'saved_message': saved_message})

def create_purchase_order(request):
    return render(request, 'create_purchase_order.html')

def vendor_payments(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'vendor_payments.html', {'saved_message': saved_message})

def reports(request):
    return render(request, 'reports.html')

def profit_loss_report(request):
    return render(request, 'profit_loss_report.html')

def balance_sheet(request):
    return render(request, 'balance_sheet.html')

def cash_flow_report(request):
    return render(request, 'cash_flow_report.html')

def financial_reports(request):
    return render(request, 'financial_reports.html')

def ai_page(request):
    return render(request, 'ai.html')

def settings_page(request):
    return render(request, 'settings.html')

def settings_users(request):
    return render(request, 'settings_users.html')

def settings_permissions(request):
    return render(request, 'settings_permissions.html')

def settings_notifications(request):
    return render(request, 'settings_notifications.html')

def settings_audit(request):
    return render(request, 'settings_audit.html')


def expenses(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'expenses.html', {'saved_message': saved_message})

def expense_detail(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'expense_detail.html', {'saved_message': saved_message})


def employee_claims(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'employee_claims.html', {'saved_message': saved_message})

def create_claim(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'create_claim.html', {'saved_message': saved_message})

def approval_queue(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'approval_queue.html', {'saved_message': saved_message})

def expense_policies(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'expense_policies.html', {'saved_message': saved_message})


def gst(request):
    return render(request, 'gst.html')

def tds(request):
    return render(request, 'tds.html')

def tax_reports(request):
    return render(request, 'tax_reports.html')

def tax_settings(request):
    return render(request, 'tax_settings.html')

def budgets(request):
    return render(request, 'budgets.html')

def budget_detail(request, budget_id):
    return render(request, 'budget_detail.html', {'budget_id': budget_id})

def forecasting(request):
    return render(request, 'forecasting.html')

def variance_analysis(request):
    return render(request, 'variance_analysis.html')

def approvals(request):
    return render(request, 'approvals.html')

def companies(request):
    return render(request, 'companies.html')

def my_profile(request):
    return render(request, 'my_profile.html')

def help_support(request):
    return render(request, 'help_support.html')