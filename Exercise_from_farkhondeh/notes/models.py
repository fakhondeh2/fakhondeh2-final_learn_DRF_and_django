from django.db import models

# Create your models here.


class Notes(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()


    def __str__(self):
        return self.title

    class Meta:

        db_table = 'notes'
        verbose_name = 'Note'
        verbose_name_plural = 'Notes'