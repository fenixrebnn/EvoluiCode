from pydantic import BaseModel, Field


class ExerciseContext(BaseModel):
    id: int | None = None
    title: str | None = None
    topic: str | None = None
    statement: str | None = None
    difficulty: str | None = None


class ConversationMessage(BaseModel):
    role: str = Field(pattern="^(user|assistant)$")
    content: str


class TutorChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=5000)
    exercise: ExerciseContext | None = None
    code: str = Field(default="", max_length=20000)
    last_result: str = Field(default="", max_length=10000)
    conversation: list[ConversationMessage] = Field(
        default_factory=list
    )


class TutorChatResponse(BaseModel):
    status: str
    reply: str | None = None
    message: str | None = None


class CodeFeedbackRequest(BaseModel):
    exercise: ExerciseContext | None = None
    code: str = Field(min_length=1, max_length=20000)
    execution_result: str = Field(default="", max_length=10000)
    expected_behavior: str | None = None
    explanation: str | None = Field(default=None, max_length=5000)
    mode: str = "code"
