from django.db import models

class Building(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='buildings/')
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Manager(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    building = models.OneToOneField(Building, on_delete=models.CASCADE, related_name='manager')

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    specialty = models.CharField(max_length=100)
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='teachers')

    def __str__(self):
        return self.name

class Group(models.Model):
    name = models.CharField(max_length=100)
    # specialty = models.CharField(max_length=100)  # Бул сапты өчүрүңүз
    date = models.DateField()
    time = models.TimeField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='groups')
    building = models.ForeignKey(Building, on_delete=models.CASCADE, related_name='groups')

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return self.name
