from django.shortcuts import render, redirect
from django.contrib.auth.hashers import check_password, make_password
from .models import *
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST

def index(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'index.html', {'saved_message': saved_message})


def branch_login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        try:
            branch = Branch_db.objects.get(username=username, status='active')
            if check_password(password, branch.password):
                request.session['branch_id'] = branch.id
                request.session['branch_name'] = branch.branch_name
                request.session['branch_code'] = branch.branch_code
                request.session['branch_username'] = branch.username
                return redirect('dashboard')
        except Branch_db.DoesNotExist:
            pass

        return render(request, 'index.html', {'error': 'Invalid username or password.'})

    return redirect('index')

def branch_logout(request):
    request.session.flush()
    return redirect('index')

def dashboard(request):
    if not request.session.get('branch_id'):
        return redirect('index')

    saved_message = request.session.pop('saved_message', None)
    return render(request, 'dashboard.html', {'saved_message': saved_message})

def dashboard(request):
    if not request.session.get('branch_id'):
        return redirect('index')

    saved_message = request.session.pop('saved_message', None)
    return render(request, 'dashboard.html', {'saved_message': saved_message})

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
    branch_id = request.session.get('branch_id')
    if not branch_id:
        return redirect('index')
    saved_message = request.session.pop('saved_message', None)
    customers = Customer_db.objects.filter(branch_id=branch_id)
    rows = [{
        'id': c.id, 'initials': ''.join(w[0] for w in c.name.split()[:2]).upper(),
        'name': c.name, 'legalName': c.company or c.name,
        'type': c.get_customer_type_display(), 'email': c.email, 'phone': c.phone or c.mobile,
        'location': ', '.join(filter(None, [c.city, c.state, c.country])),
        'gst': c.gstin, 'pan': c.pan, 'outstanding': 0,
        'credit': c.payment_terms if c.payment_terms != 'None' else f'Net {c.credit_days}d',
        'status': c.status.title()
    } for c in customers]
    return render(request, 'customers.html', {
        'saved_message': saved_message, 'rows': rows,
        'total_customers': len(rows),
        'active_customers': sum(c['status'] == 'Active' for c in rows),
        'credit_customers': sum(c['credit'] != 'Net 0d' for c in rows),
        'total_outstanding': 0
    })


@require_POST
def add_customer(request):
    branch_id = request.session.get('branch_id')
    if not branch_id:
        return JsonResponse({'success': False, 'message': 'Please login again.'}, status=401)

    data = request.POST
    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    photo = request.FILES.get('photo')

    if not name or (email and '@' not in email):
        return JsonResponse({'success': False, 'message': 'Enter a valid name and email.'}, status=400)
    if photo and (photo.size > 2 * 1024 * 1024 or photo.content_type not in ['image/jpeg', 'image/png', 'image/webp']):
        return JsonResponse({'success': False, 'message': 'Photo must be JPG, PNG or WebP under 2 MB.'}, status=400)

    customer = Customer_db.objects.create(
        branch_id=branch_id, name=name,
        company=data.get('company', '').strip(),
        contact=data.get('contact', '').strip(),
        customer_type='individual' if data.get('type') == 'Individual' else 'company',
        currency=data.get('currency', 'INR'), email=email,
        phone=data.get('phone', '').strip(), mobile=data.get('mobile', '').strip(),
        website=data.get('website', '').strip(), gstin=data.get('gstin', '').strip(),
        pan=data.get('pan', '').strip(), address=data.get('address', '').strip(),
        country=data.get('country', 'India'), state=data.get('state', ''),
        city=data.get('city', '').strip(), pincode=data.get('pincode', '').strip(),
        credit_days=int(data.get('creditDays') or 0),
        credit_limit=data.get('creditLimit') or 0,
        payment_terms=data.get('paymentTerms', 'None'),
        notes=data.get('notes', ''), photo=photo
    )
    return JsonResponse({'success': True, 'message': 'Customer added successfully.', 'id': customer.id})

def customer_details(request, customer_id):
    branch_id = request.session.get('branch_id')
    if not branch_id:
        return redirect('index')

    customer = get_object_or_404(Customer_db, id=customer_id, branch_id=branch_id)
    return render(request, 'customer_details.html', {'customer': customer, 'customer_id': customer.id, 'account_id': customer.id})

def edit_customer(request, customer_id):
    branch_id = request.session.get('branch_id')
    if not branch_id:
        return redirect('index')

    customer = get_object_or_404(Customer_db, id=customer_id, branch_id=branch_id)

    if request.method == 'POST':
        customer.name = request.POST.get('name', '').strip()
        customer.company = request.POST.get('company', '').strip()
        customer.contact = request.POST.get('contact', '').strip()
        customer.customer_type = request.POST.get('customer_type', 'company')
        customer.status = request.POST.get('status', 'active')
        customer.email = request.POST.get('email', '').strip()
        customer.phone = request.POST.get('phone', '').strip()
        customer.mobile = request.POST.get('mobile', '').strip()
        customer.website = request.POST.get('website', '').strip()
        customer.gstin = request.POST.get('gstin', '').strip()
        customer.pan = request.POST.get('pan', '').strip()
        customer.address = request.POST.get('address', '').strip()
        customer.country = request.POST.get('country', 'India')
        customer.state = request.POST.get('state', '')
        customer.city = request.POST.get('city', '').strip()
        customer.pincode = request.POST.get('pincode', '').strip()
        customer.currency = request.POST.get('currency', 'INR')
        customer.payment_terms = request.POST.get('payment_terms', 'None')
        customer.credit_days = int(request.POST.get('credit_days') or 0)
        customer.credit_limit = request.POST.get('credit_limit') or 0
        customer.notes = request.POST.get('notes', '').strip()
        if request.FILES.get('photo'):
            customer.photo = request.FILES['photo']
        customer.save()
        request.session['saved_message'] = 'Customer updated successfully.'
        return redirect('customer_details', customer_id=customer.id)

    return render(request, 'edit_customer.html', {'customer': customer, 'customer_id': customer.id})

@require_POST
def delete_customer(request, customer_id):
    branch_id = request.session.get('branch_id')
    if not branch_id:
        return redirect('index')
    customer = get_object_or_404(Customer_db, id=customer_id, branch_id=branch_id)
    customer.delete()
    request.session['saved_message'] = 'Customer deleted successfully.'
    return redirect('customers')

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
    branch_id = request.session.get('branch_id')
    if not branch_id:
        return redirect('index')

    branch = Branch_db.objects.get(id=branch_id)

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'update_profile':
            branch.branch_name = request.POST.get('branch_name', '').strip()
            branch.save()
            request.session['branch_name'] = branch.branch_name
            messages.success(request, 'Profile updated successfully.')

        elif action == 'change_password':
            current, new, confirm = (request.POST.get(k, '') for k in ('current_password', 'new_password', 'confirm_password'))
            if not check_password(current, branch.password):
                messages.error(request, 'Current password is incorrect.')
            elif len(new) < 8:
                messages.error(request, 'Password must contain at least 8 characters.')
            elif new != confirm:
                messages.error(request, 'New passwords do not match.')
            else:
                branch.password = make_password(new)
                branch.save()
                messages.success(request, 'Password changed successfully.')

        return redirect('my_profile')

    return render(request, 'my_profile.html', {'branch': branch})

def help_support(request):
    return render(request, 'help_support.html')