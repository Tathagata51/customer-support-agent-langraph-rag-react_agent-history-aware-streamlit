from typing import List

from pydantic import BaseModel, Field

class ResponseOfAgent(BaseModel):
    input:str=Field(description="The human's input")
    output:str=Field(description="The agent's output")
    chat_history:List[str]=Field(description="Previous inputs and outputs")