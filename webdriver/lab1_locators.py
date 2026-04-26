from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import   ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://the-internet.herokuapp.com/login")
print("Opened login page:",driver.title)


# HTML: <input id="username" ... >
username_field = driver.find_element (By.ID, "username")
print ("Tag name:", username_field.tag_name) #input
print ("Enabled:", username_field.is_enabled()) #true
print ("Displayed:", username_field.is_displayed()) #true

# HTML: <input name="password"
password_field = driver.find_element (By.NAME, "password")
print ("Name attr:", password_field.get_attribute ("name")) # 'password'
print ("Type attr:", password_field.get_attribute ("type")) # 'password'


# AVOID - absolute XPath (breaks if page structure changes)
# bad = driver.find element (By. XPATH, "/html/body/div[2]/div/div/form/button")

# RELATIVE XPath - preferred patterns :
# 1. By attribute
btn = driver. find element (By.XPATH, "//button [@type='submit' ]")

# 2. By text content
btn = driver. find element (By. XPATH, "//button [text ()='Login' ] ")

# 3. contains () for partial match
btn = driver. find element (By. XPATH, "//button [contains (text () , 'Login') ]")

# 4. Parent-child navigation
label = driver.find element (By. XPATH, "//div[@class='row']//label")

print ("Button text:", btn.text)



