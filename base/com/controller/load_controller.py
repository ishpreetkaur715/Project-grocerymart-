from datetime import date

from base.com.dao.category_dao import CategoryDAO
from base.com.dao.order_dao import OrderDAO
from base.com.dao.subcategory_dao import SubCategoryDAO
from base.com.vo.order_vo import OrderVO


def user_load_controller():
    try:
        subcategory_dao = SubCategoryDAO()
        category_dao = CategoryDAO()
        category_vo_list = category_dao.view_category()
        subcategory_vo_list = subcategory_dao.view_subcategory()
        print("subcategory_vo_list=", subcategory_vo_list)
        category_list = []
        subcategory_list = []
        for row in range(len(subcategory_vo_list)):
            if len(category_list) == 0:
                category_list.append({'category_id': subcategory_vo_list[row][1].category_id,
                                      'category_name': subcategory_vo_list[row][1].category_name})
            elif subcategory_vo_list[row][1].category_id != category_list[-1]['category_id']:
                category_list.append({'category_id': subcategory_vo_list[row][1].category_id,
                                      'category_name': subcategory_vo_list[row][1].category_name})

            subcategory_list.append(
                {'category_id': subcategory_vo_list[row][1].category_id,
                 'subcategory_id': subcategory_vo_list[row][0].subcategory_id,
                 'subcategory_name': subcategory_vo_list[row][0].subcategory_name})

        return category_list, subcategory_list, category_vo_list

    except Exception as ex:
        print("user_load_controller route exception occured>>>>>>>>>>", ex)


def user_update_order_status():
    try:
        order_vo = OrderVO()
        order_dao = OrderDAO()
        today_date = date.today()
        order_vo.order_status = "Awaiting Delivery"
        order_vo_list = order_dao.get_order_status(order_vo)
        if len(order_vo_list) > 0:
            for index in order_vo_list:
                order_shipped_date = index.order_shipped_date
                if today_date >= order_shipped_date:
                    new_order_vo = OrderVO()
                    new_order_vo.order_status = "Delivered"
                    new_order_vo.order_id = index.order_id
                    order_dao.update_order(new_order_vo)
            return True
        else:
            return False
    except Exception as ex:
        print("user_load_controller route exception occured>>>>>>>>>>", ex)
