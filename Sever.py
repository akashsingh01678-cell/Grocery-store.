from flask import Flask, request, jsonify
from SQL_connection import get_sql_connection
import mysql.connector
import json

import Product_Dao as products_dao
import Orders_DAO as orders_dao
import UMO_DAO as uom_dao

app = Flask(__name__)

def _json_response(payload, status=200):
    response = jsonify(payload)
    response.headers.add('Access-Control-Allow-Origin', '*')
    return response, status

def _db_connection():
    cnx = get_sql_connection()
    try:
        cnx.ping(reconnect=True, attempts=3, delay=1)
    except Exception:
        # Fallback: let downstream route return a controlled error payload.
        pass
    return cnx

def _close_connection(cnx):
    try:
        if cnx is not None and cnx.is_connected():
            cnx.close()
    except Exception:
        pass

@app.route('/getUOM', methods=['GET'])
def get_uom():
    cnx = None
    try:
        cnx = _db_connection()
        response = uom_dao.get_uoms(cnx)
        return _json_response(response, 200)
    except mysql.connector.Error as err:
        return _json_response({'error': str(err)}, 500)
    except Exception:
        return _json_response({'error': 'Unexpected server error while loading UOM.'}, 500)
    finally:
        _close_connection(cnx)

@app.route('/getProducts', methods=['GET'])
def get_products():
    cnx = None
    try:
        cnx = _db_connection()
        response = products_dao.get_all_products(cnx)
        return _json_response(response, 200)
    except mysql.connector.Error as err:
        return _json_response({'error': str(err)}, 500)
    except Exception:
        return _json_response({'error': 'Unexpected server error while loading products.'}, 500)
    finally:
        _close_connection(cnx)

@app.route('/insertProduct', methods=['POST'])
def insert_product():
    cnx = None
    try:
        request_payload = json.loads(request.form['data'])
        cnx = _db_connection()
        product_id = products_dao.insert_new_product(cnx, request_payload)
        return _json_response({'product_id': product_id}, 200)
    except KeyError:
        return _json_response({'error': "Missing expected form field 'data'."}, 400)
    except (json.JSONDecodeError, TypeError):
        return _json_response({'error': 'Invalid product payload format.'}, 400)
    except mysql.connector.Error as err:
        return _json_response({'error': str(err)}, 400)
    except Exception:
        return _json_response({'error': 'Unexpected server error while inserting product.'}, 500)
    finally:
        _close_connection(cnx)

@app.route('/getAllOrders', methods=['GET'])
def get_all_orders():
    cnx = None
    try:
        cnx = _db_connection()
        response = orders_dao.get_all_orders(cnx)
        return _json_response(response, 200)
    except mysql.connector.Error as err:
        return _json_response({'error': str(err)}, 500)
    except Exception:
        return _json_response({'error': 'Unexpected server error while loading orders.'}, 500)
    finally:
        _close_connection(cnx)

@app.route('/insertOrder', methods=['POST'])
def insert_order():
    cnx = None
    try:
        request_payload = json.loads(request.form['data'])
        cnx = _db_connection()
        order_id = orders_dao.insert_order(cnx, request_payload)
        return _json_response({'order_id': order_id}, 200)
    except KeyError:
        return _json_response({'error': "Missing expected form field 'data'."}, 400)
    except (json.JSONDecodeError, TypeError):
        return _json_response({'error': 'Invalid order payload format.'}, 400)
    except mysql.connector.Error as err:
        return _json_response({'error': str(err)}, 400)
    except Exception:
        return _json_response({'error': 'Unexpected server error while inserting order.'}, 500)
    finally:
        _close_connection(cnx)

@app.route('/deleteProduct', methods=['POST'])
def delete_product():
    cnx = None
    try:
        cnx = _db_connection()
        return_id = products_dao.delete_product(cnx, request.form['product_id'])
        return _json_response({'product_id': return_id}, 200)
    except KeyError:
        return _json_response({'error': "Missing expected form field 'product_id'."}, 400)
    except mysql.connector.Error as err:
        return _json_response({'error': str(err)}, 400)
    except Exception:
        return _json_response({'error': 'Unexpected server error while deleting product.'}, 500)
    finally:
        _close_connection(cnx)

if __name__ == "__main__":
    print("Starting Python Flask Server For Grocery Store Management System")
    app.run(port=5000)
