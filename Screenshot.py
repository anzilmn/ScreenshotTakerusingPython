# Python project to take screenshot

import pyscreenshot

# To capture the screen
ScreenShot = pyscreenshot.grab()   # inside grab() -> bbox=(10, 10, 500, 500) to capture specific area

# To display the captured screenshot
ScreenShot.show()

# To save the screenshot
ScreenShot.save("./ScreenShotProject/Screenshot.png")
