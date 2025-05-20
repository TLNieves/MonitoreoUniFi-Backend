from src.models import Item, db

class ItemService:
    @staticmethod
    def get_all_items():
        items = Item.query.all()
        return [
            {
                "id": item.id,
                "item_name": item.item_name,
                "item_position_x": item.item_position_x,
                "item_position_y": item.item_position_y
            }
            for item in items
        ]

    @staticmethod
    def get_item_by_id(item_id):
        item = Item.query.get(item_id)
        if item:
            return {
                "id": item.id,
                "item_name": item.item_name,
                "item_position_x": item.item_position_x,
                "item_position_y": item.item_position_y
            }
        return None

    @staticmethod
    def create_item(data):
        item = Item(
            item_name=data['item_name'],
            item_position_x=data.get('item_position_x'),
            item_position_y=data.get('item_position_y')
        )
        db.session.add(item)
        db.session.commit()
        return {
            "id": item.id,
            "item_name": item.item_name,
            "item_position_x": item.item_position_x,
            "item_position_y": item.item_position_y
        }

    @staticmethod
    def update_item(item_id, data):
        item = Item.query.get(item_id)
        if item:
            for key in data:
                setattr(item, key, data[key])
            db.session.commit()
            return {
                "id": item.id,
                "item_name": item.item_name,
                "item_position_x": item.item_position_x,
                "item_position_y": item.item_position_y
            }
        return None

    @staticmethod
    def delete_item(item_id):
        item = Item.query.get(item_id)
        if item:
            db.session.delete(item)
            db.session.commit()
            return True
        return False
