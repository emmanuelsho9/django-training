from django.db import models

# Create your models here.

class House(models.Mocdel):
    

    

    class Meta:
        verbose_name = _("House")
        verbose_name_plural = _("Houses")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("House_detail", kwargs={"pk": self.pk})
    



    
