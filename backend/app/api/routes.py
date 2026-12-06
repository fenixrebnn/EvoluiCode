import logging

from fastapi import APIRouter, HTTPException

from app.schemas import (
    TutorChatRequest,
    TutorChatResponse,
    CodeFeedbackRequest,
)

from app.services.ai_service import (
    generate_tutor_reply,
    generate_code_feedback,
)

router = APIRouter(prefix="/api")
logger = logging.getLogger(__name__)


@router.get("/health")
async def health():
    return {
        "status": "ok",
        "application": "EvoluiCode"
    }


@router.post("/tutor/chat", response_model=TutorChatResponse)
async def tutor_chat(data: TutorChatRequest):
    try:
        reply = await generate_tutor_reply(data)

        return TutorChatResponse(
            status="ok",
            reply=reply
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro ao conversar com a Kaia")

        raise HTTPException(
            status_code=502,
            detail="Não foi possível obter uma resposta da Kaia."
        )


@router.post("/tutor/feedback", response_model=TutorChatResponse)
async def tutor_feedback(data: CodeFeedbackRequest):
    try:
        reply = await generate_code_feedback(data)

        return TutorChatResponse(
            status="ok",
            reply=reply
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro ao analisar código")

        raise HTTPException(
            status_code=502,
            detail="Não foi possível analisar o código."
        )

