from vehicle import Driver

driver = Driver()
TIME_STEP = int(driver.getBasicTimeStep())

print("SLOW CAR CONTROLLER BASLADI")

driver.setCruisingSpeed(20.0)
driver.setSteeringAngle(0.0)

while driver.step() != -1:
    driver.setCruisingSpeed(20.0)
    driver.setSteeringAngle(0.0)