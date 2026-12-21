from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)
@dataclass
class Student():
    name: str
    age: int
    marks: float
    
    def is_passed(self) -> bool:
        logger.info("Pass/Fail checked")
        return self.marks >=40

    def to_dict(self) -> dict[str, str | int | float]:
        logger.info("Converted to dictionary")
        return {"Name": self.name, "Age": self.age, "Marks": self.marks}