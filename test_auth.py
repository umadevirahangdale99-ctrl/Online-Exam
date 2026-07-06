from student import Student
from auth import Auth
success , message = Student.register(
    2,
    "Uma",
    "umadevirahangdale99@gmail.com",
    "161123"

)

print(message)

user = Auth.login(
    "umadevirahangdale99@gmail.com",
    "161123"
)
print(user)