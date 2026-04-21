class Member:
    def __init__(self, id: int, name: str, email: str ):
        self.id = id
        self.name = name
        self.email = email

    def __str__(self) -> str:
        return f"Uzv: {self.name} | email: {self.email}"
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }
    
    @staticmethod
    def from_dict(data: dict) -> 'Member':
        return Member(
            id = data["id"],
            name = data["name"],
            email = data["email"]
        )
        