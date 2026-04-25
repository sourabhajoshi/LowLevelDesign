class FoodOrder:
  def __init__(self, order_id:str, cutsomer_name:str):
    self._order_id = order_id
    self._customer_name = cutsomer_name
    self._items: list[str] = []
    self._totel_amout = 0.0
    self._is_placed = False
    
  