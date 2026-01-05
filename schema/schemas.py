from pydantic import BaseModel,Field
from typing import Annotated,Literal

class InputSchema(BaseModel):
    gre_score:Annotated[int,Field(...,title="GRE Score",description="Enter the GRE score",examples=[314],ge=0,le=340)]
    toefl_score:Annotated[int,Field(...,title="Tofel Score",description="Enter the Tofel score",examples=[90],ge=0,le=120)]
    university_rating:Annotated[int,Field(...,title="Rating",description="Enter the rating",examples=[1])]
    sop:Annotated[float,Field(...,title="Statement of Purpose",description="Enter the SOP",examples=[4.5],le=5)]
    lor:Annotated[float,Field(...,title="Letter of Recommendation",description="Enter the LOR",examples=[4],le=5)]
    cgpa:Annotated[float,Field(...,title="GPA",description="Enter the GPA",examples=[4.7],ge=0,le=10)]
    research:Literal[0,1]


class OutputSchema(BaseModel):
    chance_of_admit:Annotated[float,Field(...,title="Chnace of Admit",description="Enter the acceptance rate",examples=[0.5])]
