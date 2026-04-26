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
# bad = driver.find_element (By. XPATH, "/html/body/div[2]/div/div/form/button")

# RELATIVE XPath - preferred patterns :
# 1. By attribute
btn = driver.find_element (By.XPATH, "//button [@type='submit' ]")

# 2. By text content
btn = driver.find_element (By. XPATH, "//button [text ()='Login' ] ")

# 3. contains () for partial match
btn = driver.find_element (By. XPATH, "//button [contains (text () , 'Login') ]")

# 4. Parent-child navigation
label = driver.find_element (By. XPATH, "//div[@class='row']//label")

print ("Button text:", btn.text)


# CSS selector syntax:

#id -> by id
#.classname -> by class
#tag -> by tag
#[attr=value] -> by attribute
#parent > child -> direct child
#elem1 elem2 -> descendant

username = driver.find_element (By. CSS_SELECTOR, "#username")
password = driver.find_element (By. CSS_SELECTOR, "input [type='password' ] ")
button = driver.find_element (By. CSS_SELECTOR, "button.radius")
label = driver.find_element (By. CSS_SELECTOR, "label [for='username' ] ")

print ("Button class:", button.get_attribute ("class"))

# Find all links on the page
all_links = driver.find_elements (By. TAG_NAME, "a")
print (f"Total links: {len(all_links)}")

# Print first 5 link texts and hrefs

for link in all_links [:5] :

    print(f" {link.text:20} > {link.get_attribute ('href')}")

# Find all input fields
inputs = driver.find_elements (By.TAG_NAME, "input")
print (f"Input fields: {len (inputs) }")

driver.quit ()