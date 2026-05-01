from app.repositories.product_repository import ProductRepository

class ProductService:
    
    @staticmethod
    def get_all():
        return ProductRepository.get_all()
    
    @staticmethod
    def get_by_id(product_id):
        return ProductRepository.get_by_id(product_id)
    
    @staticmethod
    def create(data):
        if not data.get('nombre'):
            raise ValueError('El nombre es obligatorio')
        if data.get('precio', 0) <= 0:
            raise ValueError('El precio debe ser mayor a 0')
        if data.get('stock', 0) < 0:
            raise ValueError('El stock no puede ser negativo')
        return ProductRepository.create(data)
    
    @staticmethod
    def update(product_id, data):
        if not ProductRepository.get_by_id(product_id):
            raise ValueError('Producto no encontrado')
        if data.get('precio', 0) <= 0:
            raise ValueError('El precio debe ser mayor a 0')
        if data.get('stock', 0) < 0:
            raise ValueError('El stock no puede ser negativo')
        return ProductRepository.update(product_id, data)
    
    @staticmethod
    def delete(product_id):
        if not ProductRepository.get_by_id(product_id):
            raise ValueError('Producto no encontrado')
        return ProductRepository.delete(product_id)
