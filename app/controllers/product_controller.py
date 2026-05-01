from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.product_service import ProductService

product_bp = Blueprint('products', __name__)

@product_bp.route('/')
def index():
    products = ProductService.get_all()
    return render_template('products/index.html', products=products)

@product_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        try:
            data = {
                'nombre': request.form['nombre'],
                'descripcion': request.form['descripcion'],
                'precio': float(request.form['precio']),
                'stock': int(request.form['stock'])
            }
            ProductService.create(data)
            flash('Producto creado exitosamente!', 'success')
            return redirect(url_for('products.index'))
        except Exception as e:
            flash(str(e), 'error')
    return render_template('products/create.html')

@product_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    product = ProductService.get_by_id(id)
    if not product:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('products.index'))
    
    if request.method == 'POST':
        try:
            data = {
                'nombre': request.form['nombre'],
                'descripcion': request.form['descripcion'],
                'precio': float(request.form['precio']),
                'stock': int(request.form['stock'])
            }
            ProductService.update(id, data)
            flash('Producto actualizado exitosamente!', 'success')
            return redirect(url_for('products.index'))
        except Exception as e:
            flash(str(e), 'error')
    return render_template('products/edit.html', product=product)

@product_bp.route('/<int:id>/delete', methods=['POST'])
def delete(id):
    try:
        ProductService.delete(id)
        flash('Producto eliminado exitosamente!', 'success')
    except Exception as e:
        flash(str(e), 'error')
    return redirect(url_for('products.index'))

@product_bp.route('/<int:id>')
def show(id):
    product = ProductService.get_by_id(id)
    if not product:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('products.index'))
    return render_template('products/show.html', product=product)
