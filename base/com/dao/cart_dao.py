from base import db
from base.com.vo.cart_vo import CartVO
from base.com.vo.product_vo import ProductVO


class CartDAO:
    def insert_cart(self, cart_vo):
        db.session.add(cart_vo)
        db.session.commit()

    def view_cart(self, cart_vo):
        cart_vo_list = db.session.query(CartVO, ProductVO) \
            .filter_by(cart_login_id=cart_vo.cart_login_id, cart_status=cart_vo.cart_status) \
            .join(ProductVO, CartVO.cart_product_id == ProductVO.product_id).all()
        return cart_vo_list

    def delete_cart(self, cart_id):
        cart_vo_list = CartVO.query.get(cart_id)
        db.session.delete(cart_vo_list)
        db.session.commit()

    def get_cart(self, cart_vo):
        cart_vo_list = CartVO.query.filter_by(cart_login_id=cart_vo.cart_login_id,
                                              cart_status=cart_vo.cart_status).all()
        return cart_vo_list

    def update_cart(self, cart_vo):
        db.session.merge(cart_vo)
        db.session.commit()
