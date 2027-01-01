from django.db import models

STATUS_CHOICES = [
    ('active', 'Active'),
    ('inactive', 'Inactive'),
] 
class Branch_db(models.Model):  
    branch_name = models.CharField(max_length=255) 
    branch_code = models.CharField(max_length=50,unique=True)
    username = models.CharField(max_length=150,unique=True)
    password = models.CharField(max_length=255)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='active') 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 
    def __str__(self):
        return f"{self.branch_name} ({self.branch_code})" 
    class Meta:
        db_table = 'biz_branches'
        ordering = ['-created_at']

# -----Customer----------
class Customer_db(models.Model):
    TYPE_CHOICES = [('company', 'Company / Business'), ('individual', 'Individual')]
    STATUS_CHOICES = [('active', 'Active'), ('inactive', 'Inactive')]

    branch = models.ForeignKey(Branch_db, on_delete=models.CASCADE, related_name='customers')
    name = models.CharField(max_length=255)
    company = models.CharField(max_length=255, blank=True)
    contact = models.CharField(max_length=150, blank=True)
    customer_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='company')
    currency = models.CharField(max_length=10, default='INR')
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    mobile = models.CharField(max_length=20, blank=True)
    website = models.URLField(blank=True)
    gstin = models.CharField(max_length=20, blank=True)
    pan = models.CharField(max_length=10, blank=True)
    address = models.TextField(blank=True)
    country = models.CharField(max_length=100, default='India')
    state = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=15, blank=True)
    credit_days = models.PositiveIntegerField(default=0)
    credit_limit = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    payment_terms = models.CharField(max_length=30, default='None')
    notes = models.TextField(blank=True)
    photo = models.ImageField(upload_to='customers/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'biz_customers'
        ordering = ['-created_at']