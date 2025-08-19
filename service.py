from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def get_enrollments_enrollment_id(db: Session, enrollment_id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.enrollment_id == enrollment_id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date

    record_to_be_added = {
        "course_id": course_id,
        "student_id": student_id,
        "enrollment_date": enrollment_date,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def put_enrollments_enrollment_id(
    db: Session, raw_data: schemas.PutEnrollmentsEnrollmentId
):
    enrollment_id: int = raw_data.enrollment_id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.enrollment_id == enrollment_id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "course_id": course_id,
            "student_id": student_id,
            "enrollment_id": enrollment_id,
            "enrollment_date": enrollment_date,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res


async def delete_enrollments_enrollment_id(db: Session, enrollment_id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.enrollment_id == enrollment_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def get_courses_course_id(db: Session, course_id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    course_name: str = raw_data.course_name
    description: str = raw_data.description

    record_to_be_added = {"course_name": course_name, "description": description}
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_courses_course_id(db: Session, raw_data: schemas.PutCoursesCourseId):
    course_id: int = raw_data.course_id
    course_name: str = raw_data.course_name
    description: str = raw_data.description

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "course_id": course_id,
            "course_name": course_name,
            "description": description,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def delete_courses_course_id(db: Session, course_id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.course_id == course_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    full_name: str = raw_data.full_name
    dob: datetime.date = raw_data.dob
    gender: str = raw_data.gender
    contact_number: str = raw_data.contact_number
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {
        "dob": dob,
        "email": email,
        "gender": gender,
        "password": password,
        "full_name": full_name,
        "contact_number": contact_number,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    full_name: str = raw_data.full_name
    dob: datetime.date = raw_data.dob
    gender: str = raw_data.gender
    contact_number: str = raw_data.contact_number
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "dob": dob,
            "email": email,
            "gender": gender,
            "password": password,
            "full_name": full_name,
            "student_id": student_id,
            "contact_number": contact_number,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def get_classes(db: Session):

    query = db.query(models.Classes)

    classes_all = query.all()
    classes_all = (
        [new_data.to_dict() for new_data in classes_all] if classes_all else classes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"classes_all": classes_all},
    }
    return res


async def get_classes_class_id(db: Session, class_id: int):

    query = db.query(models.Classes)
    query = query.filter(and_(models.Classes.class_id == class_id))

    classes_one = query.first()

    classes_one = (
        (
            classes_one.to_dict()
            if hasattr(classes_one, "to_dict")
            else vars(classes_one)
        )
        if classes_one
        else classes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"classes_one": classes_one},
    }
    return res


async def post_classes(db: Session, raw_data: schemas.PostClasses):
    course_id: int = raw_data.course_id
    teacher_id: int = raw_data.teacher_id
    schedule: str = raw_data.schedule

    record_to_be_added = {
        "schedule": schedule,
        "course_id": course_id,
        "teacher_id": teacher_id,
    }
    new_classes = models.Classes(**record_to_be_added)
    db.add(new_classes)
    db.commit()
    db.refresh(new_classes)
    classes_inserted_record = new_classes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"classes_inserted_record": classes_inserted_record},
    }
    return res


async def put_classes_class_id(db: Session, raw_data: schemas.PutClassesClassId):
    class_id: int = raw_data.class_id
    course_id: int = raw_data.course_id
    teacher_id: int = raw_data.teacher_id
    schedule: str = raw_data.schedule

    query = db.query(models.Classes)
    query = query.filter(and_(models.Classes.class_id == class_id))
    classes_edited_record = query.first()

    if classes_edited_record:
        for key, value in {
            "class_id": class_id,
            "schedule": schedule,
            "course_id": course_id,
            "teacher_id": teacher_id,
        }.items():
            setattr(classes_edited_record, key, value)

        db.commit()
        db.refresh(classes_edited_record)

        classes_edited_record = (
            classes_edited_record.to_dict()
            if hasattr(classes_edited_record, "to_dict")
            else vars(classes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"classes_edited_record": classes_edited_record},
    }
    return res


async def delete_classes_class_id(db: Session, class_id: int):

    query = db.query(models.Classes)
    query = query.filter(and_(models.Classes.class_id == class_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        classes_deleted = record_to_delete.to_dict()
    else:
        classes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"classes_deleted": classes_deleted},
    }
    return res


async def get_teachers(db: Session):

    query = db.query(models.Teachers)

    teachers_all = query.all()
    teachers_all = (
        [new_data.to_dict() for new_data in teachers_all]
        if teachers_all
        else teachers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_all": teachers_all},
    }
    return res


async def get_teachers_teacher_id(db: Session, teacher_id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.teacher_id == teacher_id))

    teachers_one = query.first()

    teachers_one = (
        (
            teachers_one.to_dict()
            if hasattr(teachers_one, "to_dict")
            else vars(teachers_one)
        )
        if teachers_one
        else teachers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_one": teachers_one},
    }
    return res


async def post_teachers(db: Session, raw_data: schemas.PostTeachers):
    full_name: str = raw_data.full_name
    subject: str = raw_data.subject
    email: str = raw_data.email

    record_to_be_added = {"email": email, "subject": subject, "full_name": full_name}
    new_teachers = models.Teachers(**record_to_be_added)
    db.add(new_teachers)
    db.commit()
    db.refresh(new_teachers)
    teachers_inserted_record = new_teachers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_inserted_record": teachers_inserted_record},
    }
    return res


async def put_teachers_teacher_id(db: Session, raw_data: schemas.PutTeachersTeacherId):
    teacher_id: int = raw_data.teacher_id
    full_name: str = raw_data.full_name
    subject: str = raw_data.subject
    email: str = raw_data.email

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.teacher_id == teacher_id))
    teachers_edited_record = query.first()

    if teachers_edited_record:
        for key, value in {
            "email": email,
            "subject": subject,
            "full_name": full_name,
            "teacher_id": teacher_id,
        }.items():
            setattr(teachers_edited_record, key, value)

        db.commit()
        db.refresh(teachers_edited_record)

        teachers_edited_record = (
            teachers_edited_record.to_dict()
            if hasattr(teachers_edited_record, "to_dict")
            else vars(teachers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_edited_record": teachers_edited_record},
    }
    return res


async def delete_teachers_teacher_id(db: Session, teacher_id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.teacher_id == teacher_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teachers_deleted = record_to_delete.to_dict()
    else:
        teachers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_deleted": teachers_deleted},
    }
    return res
