class Car:
  """
    car with attributes : brand, model and speed
  """
  def __init__(self, brand:str, model:str):
    self.brand = brand
    self.model = model
    self.speed = 0
    
  def accelerate(self, increment:int) -> None:
    self.speed += increment
    
  def display_status(self) ->None:
    print(f"{self.brand} is running at {self.speed} km/h")
    
if __name__ == "__main__":
  corolla = Car("Toyata", "Corolla")
  corolla.accelerate(20)
  
  corolla.display_status()