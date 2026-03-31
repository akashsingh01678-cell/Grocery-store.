from SQL_connection import get_sql_connection

def get_all_products(connection):
    cursor = connection.cursor()
    # Logic: Join Products with Categories and Product_Variants to get the price
    query = ("""
        SELECT 
            p.product_id, 
            p.name, 
            p.unit_type, 
            v.price, 
            c.name as category_name 
        FROM products p
        INNER JOIN categories c ON p.category_id = c.category_id
        LEFT JOIN product_variants v ON p.product_id = v.product_id
        WHERE p.is_active = 1
    """)
    cursor.execute(query)
    
    response = []
    for (product_id, name, unit_type, price, category_name) in cursor:
        response.append({
            'product_id': product_id,
            'name': name,
            'unit_type': unit_type,
            'price': float(price) if price else 0, # Decimal must be cast to float for JSON
            'category_name': category_name
        })
    cursor.close()
    return response

def insert_new_product(connection, product):
    cursor = connection.cursor()
    # Step 1: Insert into products table
    query = ("INSERT INTO products "
             "(name, category_id, description_product, brand, unit_type) "
             "VALUES (%s, %s, %s, %s, %s)")
    
    data = (
        product['name'], 
        product['category_id'], 
        product.get('description'), 
        product.get('brand'), 
        product['unit_type']
    )

    cursor.execute(query, data)
    product_id = cursor.lastrowid
    
    # Step 2: High-Level Advice - You MUST insert a default variant 
    # otherwise your product has no price in the system.
    variant_query = ("INSERT INTO product_variants "
                     "(product_id, sku, size_weight, price, stock_quantity) "
                     "VALUES (%s, %s, %s, %s, %s)")
    
    variant_data = (
        product_id, 
        f"SKU-{product_id}", # Generating a basic SKU
        product['unit_type'], 
        product['price'], 
        product.get('stock', 0)
    )
    
    cursor.execute(variant_query, variant_data)
    connection.commit()
    cursor.close()

    return product_id

def delete_product(connection, product_id):
    cursor = connection.cursor()
    # SECURITY FIX: Parameterized query to prevent SQL Injection
    query = "DELETE FROM products WHERE product_id = %s"
    cursor.execute(query, (product_id,))
    connection.commit()
    cursor.close()
    return product_id

if __name__ == '__main__':
    def verify_category_exists(connection, category_id):
        cursor = connection.cursor()
        query = "SELECT COUNT(*) FROM categories WHERE category_id = %s"
        cursor.execute(query, (category_id,))
        (count,) = cursor.fetchone()
        cursor.close()
        return count > 0

    connection = get_sql_connection()
    cat_id = 1
    
    if verify_category_exists(connection, cat_id):
        new_product_id = insert_new_product(connection, {
            'name': 'Potatoes',
            'category_id': cat_id,
            'description': 'Fresh brown potatoes',
            'brand': 'Local Farmers',
            'unit_type': 'kg',
            'price': 40.00,
            'stock': 100
        })
        print(f"Success! Product ID: {new_product_id}")
    else:
        print(f"Error: Category {cat_id} not found. Create the category first!")