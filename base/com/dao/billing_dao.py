from base import db
from base.com.vo.billing_vo import BillingVO


class BillingDAO:
    def insert_billing_details(self, billing_vo):
        db.session.add(billing_vo)
        db.session.commit()

    def search_billing_details(self, billing_vo):
        billing_vo_list = BillingVO.query \
            .filter_by(billing_user_address=billing_vo.billing_user_address) \
            .filter_by(billing_user_mobile=billing_vo.billing_user_mobile) \
            .all()
        return billing_vo_list
