from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_name: str
    description: Optional[str]=None


class ReadCourses(BaseModel):
    course_name: str
    description: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    full_name: str
    dob: Optional[datetime.date]=None
    gender: Optional[str]=None
    contact_number: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None


class ReadStudents(BaseModel):
    full_name: str
    dob: Optional[datetime.date]=None
    gender: Optional[str]=None
    contact_number: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Classes(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    schedule: Optional[str]=None


class ReadClasses(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    schedule: Optional[str]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    full_name: str
    subject: Optional[str]=None
    email: Optional[str]=None


class ReadTeachers(BaseModel):
    full_name: str
    subject: Optional[str]=None
    email: Optional[str]=None
    class Config:
        from_attributes = True




class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutEnrollmentsEnrollmentId(BaseModel):
    enrollment_id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesCourseId(BaseModel):
    course_id: Optional[int]=None
    course_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    full_name: Optional[str]=None
    dob: Optional[Any]=None
    gender: Optional[str]=None
    contact_number: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsStudentId(BaseModel):
    student_id: Optional[int]=None
    full_name: Optional[str]=None
    dob: Optional[Any]=None
    gender: Optional[str]=None
    contact_number: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostClasses(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    schedule: Optional[str]=None

    class Config:
        from_attributes = True



class PutClassesClassId(BaseModel):
    class_id: Optional[int]=None
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    schedule: Optional[str]=None

    class Config:
        from_attributes = True



class PostTeachers(BaseModel):
    full_name: Optional[str]=None
    subject: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PutTeachersTeacherId(BaseModel):
    teacher_id: Optional[int]=None
    full_name: Optional[str]=None
    subject: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True

