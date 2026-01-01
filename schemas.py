from typing import Optional
from pydantic import BaseModel, ConfigDict


class Sstudentpost(BaseModel):
    name: str
    age: int
    higher_education: Optional[bool] = None
    payment_status: bool
    


class Sstudentget(Sstudentpost):
    id: int
    
    model_config = ConfigDict(from_attributes=True)
    

class SstudentPostExample(BaseModel):
    Created: bool
    student_id: int
    
    
class SstudentDelete(BaseModel):
    Deleted: bool
    student_id: int