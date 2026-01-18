from django.db import models

class ProjectModel(models.Model):
    STATUS_TYPE=[
        ('Pending','Pending'),
        ('Ongoing','Ongoing'),
        ('Completed','Completed'),

        ]
    projectName=models.CharField(max_length=50,null=True)
    Description=models.TextField(null=True)
    status=models.CharField(choices=STATUS_TYPE,max_length=50,null=True)

    def __str__(self):
        return self.projectName
    
