from dataclasses import dataclass

@dataclass
class Student():
    name: str
    age: int
    marks: float
    
    def is_passed(self) -> bool:
        return self.marks >=40

    def to_dict(self) -> dict[str, str | int | float]:
        return {"Name": self.name, "Age": self.age, "Marks": self.marks}