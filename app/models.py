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