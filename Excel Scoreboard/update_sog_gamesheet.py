import time
import xlwings as xw
from requests_html import HTMLSession

# URL of the game page on GameSheet website
GAMESHEET_URL = "https://gamesheetstats.com/seasons/6740/games/1963600"

# Excel settings
EXCEL_FILE = "GT vs. KSU Scoreboard.xlsm" 
AWAY_CELL = "G15"  # Cell for Left SOG
HOME_CELL = "G16"  # Cell for Right SOG

# Set up requests-html session to render JavaScript content
session = HTMLSession()

# Function to fetch SOG values using requests-html
def fetch_sog():
    try:
        # Get the page with JavaScript rendered (and wait for it to load)
        response = session.get(GAMESHEET_URL)
        response.html.render(sleep=5)
        # Find elements that contain "SOG: __"
        sog_elements = response.html.xpath("//*[contains(text(), 'SOG:')]")
        if len(sog_elements) < 2:
            print("ERROR: Could not find two SOG values on the page.")
            return None, None
        # Extract numbers from "SOG: __" strings
        left_sog = int(sog_elements[0].text.split("SOG:")[-1].strip())
        right_sog = int(sog_elements[1].text.split("SOG:")[-1].strip())
        return left_sog, right_sog
    except Exception as e:
        print("Error fetching SOG: " + str(e))
        return None, None

# Function to update the open Excel workbook
def update_excel(left_sog, right_sog):
    try:
        # Attach to the existing open Excel application
        app = xw.apps.active  # Use the active Excel instance (already running)
        wb = app.books[EXCEL_FILE]  # Access the already open workbook by its name
        ws = wb.sheets[0]  # Get the first sheet (or specify the sheet name, e.g., "Sheet1")
        print("Updating cell " + AWAY_CELL + " with value: " + str(left_sog))
        print("Updating cell " + HOME_CELL + " with value: " + str(right_sog))
        # Update the specific cells
        ws.range(AWAY_CELL).value = left_sog
        ws.range(HOME_CELL).value = right_sog
        wb.save()  # Save the workbook after updates
        print("Excel updated: Left SOG=" + str(left_sog) + ", Right SOG=" + str(right_sog))
    except Exception as e:
        print("Error updating Excel: " + str(e))

# Continuous loop to fetch & update every 5 seconds
while True:
    print("Fetching latest SOG from GameSheet...")
    left_sog, right_sog = fetch_sog()
    if left_sog is not None and right_sog is not None:
        update_excel(left_sog, right_sog)
    print("Waiting 5 seconds before next update...\n")
    time.sleep(5)
