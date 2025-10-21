from repositories.user_repository import UserRepository
from fastapi import HTTPException

class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository
        
    def create_user(self, user_data: dict):
        existing_user = self.repository.get_by_email(user_data["email"])
        if existing_user:
            raise HTTPException(status_code=400, detail="Email já cadastrado")
        return self.repository.create(user_data)
        
    def get_users(self):
        return self.repository.get_all()
    
    def get_user_by_id(self, user_id: int):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")
        return user
    
    def delete_user(self, user_id: int):
        user = self.repository.delete(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")
        return {
            "message": "Usuário deletado com sucesso"
        }