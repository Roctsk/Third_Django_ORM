from django.db import models


class Post(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date_publication = models.DateTimeField(auto_now_add = True)

    def edit_text(self,new_description ):
        self.description = new_description
        self.save()


class Comment(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE , related_name="comments")
    autor = models.CharField(max_length=100)
    text = models.TextField()
    data = models.DateTimeField(auto_now_add = True)



    

