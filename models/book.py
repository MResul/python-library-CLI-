class Book:
    id: int
    title: str
    author: str
    publication_year: int
    is_available: bool

    def __init__(self, id, title, author, publication_year, is_available=True):
        self.id = id
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self._is_available = is_available

    @property
    def is_available(self) -> bool:
    
        return self._is_available
    def __str__(self) -> str:
        if self.is_available:
            status = "Movcuddur"
        else:
            status = "borc verilib"
        
        return f"Kitab: {self.title} | Muellif: {self.author} | il: {self.publication_year} | status: {status}"
    
    def __repr__(self) -> str:
        return (f"Book(id={self.id}, title='{self.title}', author='{self.author}', "
                f"year={self.publication_year}, available={self._is_available})")
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, Book):
            return False
        
        return self.id == other.id
    def __lt__(self, other) -> bool:
        if self.publication_year == other.publication_year:
            return True
        else:
            return False
        
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_availale": self.is_available
        }
    @staticmethod
    def from_dict(data: dict) -> 'Book':
        return Book(
            id = data["id"],
            title = data["title"],
            author = data["author"],
            publication_year = data["publication_year"],
            is_available = data["is_available"]
        )