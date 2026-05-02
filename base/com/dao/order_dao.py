from base import db
from base.com.vo.billing_vo import BillingVO
from base.com.vo.cart_vo import CartVO
from base.com.vo.order_vo import OrderVO
from base.com.vo.product_vo import ProductVO


class OrderDAO:
    def insert_order(self, order_vo):
        db.session.add(order_vo)
        db.session.commit()

    def view_order(self, order_vo):
        order_vo_list = OrderVO.query.filter_by(order_status='Awaiting Delivery',
                                                order_login_id=order_vo.order_login_id).all()
        print(order_vo_list)
        if len(order_vo_list) > 0:
            last_order = order_vo_list[-1]
            cart_id = last_order.order_cart_id
            order_cart_id_list = cart_id.split(",")
            order_cart_id_list.pop()
            billing_vo_list = BillingVO.query.filter_by(billing_id=last_order.order_billing_id).all()
            updated_order_vo_list = []
            for index in order_cart_id_list:
                cart_vo = CartVO()
                cart_vo.cart_id = index
                order = db.session.query(CartVO, ProductVO) \
                    .filter_by(cart_id=cart_vo.cart_id) \
                    .filter(CartVO.cart_product_id == ProductVO.product_id).all()
                order = list(order[0])
                order.append(last_order)
                order.append(billing_vo_list[-1])
                order = tuple(order)
                updated_order_vo_list.append(order)
            print("updated_order_vo_list", updated_order_vo_list)
            return updated_order_vo_list
        else:
            return None

    def update_order(self, new_order_vo):
        db.session.merge(new_order_vo)
        db.session.commit()

    def get_order_status(self, order_vo):
        order_vo_list = OrderVO.query.filter_by(order_status=order_vo.order_status).all()
        return order_vo_list

    def get_order(self, order_vo):
        order_vo_list = \
            OrderVO.query.filter_by(order_status='Awaiting Delivery', order_login_id=order_vo.order_login_id,
                                    order_id=order_vo.order_id).all()
        order_cart_id = order_vo_list[0].order_cart_id
        order_cart_id_list = order_cart_id.split(",")
        order_cart_id_list.pop()
        return order_cart_id_list

    def view_past_order(self, order_vo):
        order_vo_list = \
            OrderVO.query.filter_by(order_status='Delivered', order_login_id=order_vo.order_login_id).all()
        return order_vo_list

    def admin_view_order(self):
        order_vo_list = (db.session.query(BillingVO, OrderVO).filter(
            BillingVO.billing_id == OrderVO.order_billing_id).all())
        return order_vo_list

    def admin_view_bill(self, order_vo):
        order_vo_list = OrderVO.query.filter_by(order_id=order_vo.order_id).all()
        print(order_vo_list)
        if len(order_vo_list) > 0:
            cart_id = order_vo_list[0].order_cart_id
            print("cart_id======", cart_id)
            order_cart_id_list = cart_id.split(",")
            order_cart_id_list.pop()
            updated_order_vo_list = []
            for index in order_cart_id_list:
                cart_vo = CartVO()
                cart_vo.cart_id = index
                order = db.session.query(CartVO, ProductVO) \
                    .filter_by(cart_id=cart_vo.cart_id) \
                    .filter(CartVO.cart_product_id == ProductVO.product_id).all()
                order = list(order[0])
                last_order = order_vo_list[-1]
                order.append(last_order)
                order = tuple(order)
                updated_order_vo_list.append(order)
            print("updated_order_vo_list", updated_order_vo_list)
            return updated_order_vo_list
        else:
            return None

    def count_order(self):
        count_order= OrderVO.query.count()
        return count_order
