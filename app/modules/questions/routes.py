
from fastapi import APIRouter, Depends

from database.connection import SessionLocal
from app.models.question import Question
from app.models.user import User
from app.schemas.question_schema import QuestionCreate
from app.security.auth import get_current_user, require_admin


router = APIRouter()


# ==========================================
# LISTADO DE PREGUNTAS
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_questions(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        questions = db.query(Question).all()

        return [
            {
                "id": question.id,
                "template_id": question.template_id,
                "texto": question.texto,
                "orden": question.orden,
                "activo": question.activo
            }
            for question in questions
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE PREGUNTAS
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_question(
    question: QuestionCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        new_question = Question(
            template_id=question.template_id,
            texto=question.texto,
            orden=question.orden
        )

        db.add(new_question)
        db.commit()
        db.refresh(new_question)

        return {
            "id": new_question.id,
            "template_id": new_question.template_id,
            "texto": new_question.texto,
            "orden": new_question.orden
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
