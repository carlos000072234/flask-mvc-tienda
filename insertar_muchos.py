from app import create_app, db
from app.models.product_model import Product

app = create_app()

with app.app_context():
    # Verificar si ya hay productos
    count = Product.query.count()
    if count > 0:
        print(f"⚠️ Ya existen {count} productos. ¿Deseas eliminarlos e insertar nuevos?")
        respuesta = input("Escribe 'si' para reiniciar: ")
        if respuesta.lower() == 'si':
            db.session.query(Product).delete()
            db.session.commit()
            print("🗑️ Productos eliminados")
    
    # Productos variados
    productos_data = [
        ("Laptop Gaming ASUS ROG", "Intel i7, RTX 3060, 16GB RAM, 1TB SSD", 1299.99, 8),
        ("Monitor LG UltraWide", "29 pulgadas, curvo, resolución 2560x1080", 299.99, 12),
        ("Teclado Redragon Kumara", "Teclado mecánico RGB, switches rojos", 49.99, 50),
        ("Mouse Razer DeathAdder", "Mouse gaming 20000 DPI, RGB", 49.99, 35),
        ("Silla Gamer Corsair", "Silla ergonómica, soporte lumbar ajustable", 299.99, 7),
        ("Webcam Razer Kiyo", "1080p 60fps, anillo de luz", 99.99, 10),
        ("Micrófono Blue Yeti", "Micrófono USB para streaming", 129.99, 15),
        ("Disco Duro Externo 2TB", "USB 3.0, portátil", 79.99, 40),
        ("Router TP-Link WiFi 6", "Doble banda, 2400 Mbps", 89.99, 18),
        ("Cargador Portátil 20000mAh", "Power bank con carga rápida", 39.99, 60),
        ("Smartwatch Xiaomi", "Monitor cardiaco, GPS, 5ATM", 149.99, 25),
        ("Parlante JBL Flip 6", "Bluetooth, resistente al agua", 129.99, 22),
        ("Cámara GoPro HERO11", "5.3K, estabilización HyperSmooth", 399.99, 6),
        ("Drone DJI Mini 2", "4K, 31 minutos de vuelo", 449.99, 4),
        ("Tablet Samsung Tab S8", "11 pulgadas, 128GB, S Pen incluido", 699.99, 9),
        ("Impresora Epson EcoTank", "Sistema de tanque de tinta", 299.99, 14),
        ("Proyector Epson", "Full HD, 3000 lúmenes", 499.99, 5),
        ("Mousepad XXL", "Tamaño 900x400mm, superficie de tela", 19.99, 100),
        ("Hub USB-C 7 en 1", "HDMI, USB 3.0, Ethernet, SD card", 29.99, 45),
        ("Funda Laptop 15.6''", "Anti choques, diseño elegante", 15.99, 80)
    ]
    
    for nombre, desc, precio, stock in productos_data:
        producto = Product(
            nombre=nombre,
            descripcion=desc,
            precio=precio,
            stock=stock
        )
        db.session.add(producto)
    
    db.session.commit()
    
    total = Product.query.count()
    print(f"\n✅ {total} productos insertados exitosamente!")
    print("\n📊 Resumen:")
    
    # Estadísticas
    from sqlalchemy import func
    precio_promedio = db.session.query(func.avg(Product.precio)).scalar()
    stock_total = db.session.query(func.sum(Product.stock)).scalar()
    
    print(f"  • Precio promedio: ${precio_promedio:.2f}")
    print(f"  • Stock total: {stock_total} unidades")
    print(f"  • Productos con bajo stock (<10): {Product.query.filter(Product.stock < 10).count()}")
    
    print("\n📋 Primeros 5 productos:")
    for p in Product.query.limit(5).all():
        print(f"  • {p.id}. {p.nombre} - ${p.precio} - Stock: {p.stock}")
