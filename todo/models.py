from mongoengine import Document, StringField, BooleanField, DateTimeField, ReferenceField
import datetime

# Define User
class User(Document):
    username = StringField(required=True, unique=True, max_length=100)
    password = StringField(required=True)
    email = StringField(required=False)

# Define Task
class Task(Document):
    user = ReferenceField(User, required=False)
    title = StringField(max_length=200, required=True)
    description = StringField()
    completed = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.datetime.utcnow)

    def __str__(self):
        return self.title
