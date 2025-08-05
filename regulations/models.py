from django.db import models

class Agency(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name

class Snapshot(models.Model):
    agency = models.ForeignKey(Agency, on_delete=models.CASCADE)
    captured_at = models.DateTimeField(auto_now_add=True)
    checksum = models.CharField(max_length=64)
    word_count = models.IntegerField()
    density_score = models.FloatField()  # custom metric: words/section

    def __str__(self):
        return f"{self.agency.name} @ {self.captured_at.date()}"

class Regulation(models.Model):
    snapshot = models.ForeignKey(Snapshot, on_delete=models.CASCADE, related_name='regulations')
    title = models.CharField(max_length=255)
    part = models.CharField(max_length=20)
    section = models.CharField(max_length=20)
    text = models.TextField()

    def __str__(self):
        return f"{self.title} - Part {self.part} - §{self.section}"
