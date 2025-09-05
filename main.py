import django_setup
from instagram.models import Post , Comment

post = Post.objects.create(title="Мій перший пост", description="Це вміст блогу")

post.description = "Оновлений текст посту"
post.save()



print("Коментарі до поста:")
for comment in post.comments.all():
    print(f"{comment.autor}: {comment.text}")