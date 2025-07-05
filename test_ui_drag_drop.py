
import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import os

class WidgetDragDropTests(unittest.TestCase):
    
    def setUp(self):
        """Set up the test environment"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1200,800")
        chrome_options.add_argument("--remote-debugging-port=9222")
        
        # Use system ChromeDriver
        service = Service("/usr/bin/chromedriver")
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.implicitly_wait(10)
        
        # Navigate to the application
        self.driver.get("http://0.0.0.0:3000")
        
        # Wait for login or redirect to home
        try:
            # Try to login if needed
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.NAME, "login"))
            )
            # Fill login form if present
            username_field = self.driver.find_element(By.NAME, "login")
            password_field = self.driver.find_element(By.NAME, "password")
            username_field.send_keys("testuser")
            password_field.send_keys("testpass")
            login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            login_button.click()
        except TimeoutException:
            # Already logged in or no login required
            pass
        
        # Wait for dashboard to load
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.ID, "dashboard"))
        )
    
    def tearDown(self):
        """Clean up after tests"""
        self.driver.quit()
    
    def test_widgets_are_present(self):
        """Test that both widgets are present on the dashboard"""
        dashboard = self.driver.find_element(By.ID, "dashboard")
        
        # Check for task widget
        task_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.did-i")
        self.assertTrue(task_widget.is_displayed(), "Task widget should be visible")
        
        # Check for events widget
        events_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.events")
        self.assertTrue(events_widget.is_displayed(), "Events widget should be visible")
        
        print("✓ Both widgets are present and visible")
    
    def test_drag_handles_are_present(self):
        """Test that both widgets have drag handles"""
        task_handle = self.driver.find_element(By.CSS_SELECTOR, ".card.did-i .widget-drag-handle")
        events_handle = self.driver.find_element(By.CSS_SELECTOR, ".card.events .widget-drag-handle")
        
        self.assertTrue(task_handle.is_displayed(), "Task widget drag handle should be visible")
        self.assertTrue(events_handle.is_displayed(), "Events widget drag handle should be visible")
        
        print("✓ Both drag handles are present and visible")
    
    def test_drag_left_widget_to_right_position(self):
        """Test dragging the left widget to the right position"""
        dashboard = self.driver.find_element(By.ID, "dashboard")
        
        # Get initial widget order
        widgets_before = dashboard.find_elements(By.CSS_SELECTOR, ".card[data-widget-id]")
        initial_order = [w.get_attribute("data-widget-id") for w in widgets_before]
        print(f"Initial widget order: {initial_order}")
        
        # Find the widgets and their drag handles
        task_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.did-i")
        events_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.events")
        task_handle = task_widget.find_element(By.CSS_SELECTOR, ".widget-drag-handle")
        
        # Get initial positions
        task_rect = task_widget.location
        events_rect = events_widget.location
        
        print(f"Task widget position: {task_rect}")
        print(f"Events widget position: {events_rect}")
        
        # Perform drag operation - drag task widget to the bottom of events widget
        actions = ActionChains(self.driver)
        
        # Calculate drop position - bottom of events widget
        events_rect = events_widget.rect
        drop_x = events_rect['x'] + events_rect['width'] // 2
        drop_y = events_rect['y'] + events_rect['height'] - 10  # Near bottom
        
        print(f"Dragging to position: ({drop_x}, {drop_y})")
        
        # Perform the drag
        actions.click_and_hold(task_handle).perform()
        time.sleep(0.5)  # Brief pause to ensure drag starts
        
        actions.move_by_offset(drop_x - task_handle.location['x'], 
                              drop_y - task_handle.location['y']).perform()
        time.sleep(0.5)  # Brief pause before drop
        
        actions.release().perform()
        time.sleep(1)  # Wait for DOM updates
        
        # Check if order changed
        widgets_after = dashboard.find_elements(By.CSS_SELECTOR, ".card[data-widget-id]")
        final_order = [w.get_attribute("data-widget-id") for w in widgets_after]
        print(f"Final widget order: {final_order}")
        
        # Verify the order changed
        self.assertNotEqual(initial_order, final_order, "Widget order should have changed")
        self.assertEqual(final_order[1], "did-i", "Task widget should be second (after events)")
        self.assertEqual(final_order[0], "events", "Events widget should be first")
        
        print("✓ Successfully dragged left widget to right position")
    
    def test_drag_right_widget_to_left_position(self):
        """Test dragging the right widget to the left position"""
        dashboard = self.driver.find_element(By.ID, "dashboard")
        
        # First ensure events widget is on the right (reset state)
        widgets = dashboard.find_elements(By.CSS_SELECTOR, ".card[data-widget-id]")
        if widgets[0].get_attribute("data-widget-id") != "did-i":
            # Need to reset - drag task widget back to left
            task_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.did-i")
            events_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.events")
            task_handle = task_widget.find_element(By.CSS_SELECTOR, ".widget-drag-handle")
            
            actions = ActionChains(self.driver)
            events_rect = events_widget.rect
            drop_x = events_rect['x'] + events_rect['width'] // 2
            drop_y = events_rect['y'] + 10  # Top of events widget
            
            actions.drag_and_drop_by_offset(task_handle, 
                                          drop_x - task_handle.location['x'],
                                          drop_y - task_handle.location['y']).perform()
            time.sleep(1)
        
        # Get initial order
        widgets_before = dashboard.find_elements(By.CSS_SELECTOR, ".card[data-widget-id]")
        initial_order = [w.get_attribute("data-widget-id") for w in widgets_before]
        print(f"Initial order for right-to-left test: {initial_order}")
        
        # Now drag events widget to the left
        events_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.events")
        task_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.did-i")
        events_handle = events_widget.find_element(By.CSS_SELECTOR, ".widget-drag-handle")
        
        # Calculate drop position - top of task widget
        task_rect = task_widget.rect
        drop_x = task_rect['x'] + task_rect['width'] // 2
        drop_y = task_rect['y'] + 10  # Near top of task widget
        
        print(f"Dragging events widget to position: ({drop_x}, {drop_y})")
        
        # Perform the drag
        actions = ActionChains(self.driver)
        actions.click_and_hold(events_handle).perform()
        time.sleep(0.5)
        
        actions.move_by_offset(drop_x - events_handle.location['x'],
                              drop_y - events_handle.location['y']).perform()
        time.sleep(0.5)
        
        actions.release().perform()
        time.sleep(1)
        
        # Check final order
        widgets_after = dashboard.find_elements(By.CSS_SELECTOR, ".card[data-widget-id]")
        final_order = [w.get_attribute("data-widget-id") for w in widgets_after]
        print(f"Final order after right-to-left drag: {final_order}")
        
        # Verify the order changed correctly
        self.assertNotEqual(initial_order, final_order, "Widget order should have changed")
        self.assertEqual(final_order[0], "events", "Events widget should be first")
        self.assertEqual(final_order[1], "did-i", "Task widget should be second")
        
        print("✓ Successfully dragged right widget to left position")
    
    def test_drag_visual_feedback(self):
        """Test that visual feedback appears during drag operations"""
        dashboard = self.driver.find_element(By.ID, "dashboard")
        task_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.did-i")
        events_widget = dashboard.find_element(By.CSS_SELECTOR, ".card.events")
        task_handle = task_widget.find_element(By.CSS_SELECTOR, ".widget-drag-handle")
        
        actions = ActionChains(self.driver)
        
        # Start dragging
        actions.click_and_hold(task_handle).perform()
        time.sleep(0.2)
        
        # Check for dragging class
        self.assertIn("widget-dragging", task_widget.get_attribute("class"), 
                     "Task widget should have widget-dragging class during drag")
        
        # Move over events widget
        events_rect = events_widget.rect
        actions.move_by_offset(events_rect['x'] - task_handle.location['x'],
                              events_rect['y'] - task_handle.location['y']).perform()
        time.sleep(0.2)
        
        # Check for drag-over class on events widget
        self.assertIn("widget-drag-over", events_widget.get_attribute("class"),
                     "Events widget should have widget-drag-over class when dragged over")
        
        # Release
        actions.release().perform()
        time.sleep(0.5)
        
        # Check classes are removed
        self.assertNotIn("widget-dragging", task_widget.get_attribute("class"),
                        "Task widget should not have widget-dragging class after drag")
        self.assertNotIn("widget-drag-over", events_widget.get_attribute("class"),
                        "Events widget should not have widget-drag-over class after drag")
        
        print("✓ Visual feedback works correctly during drag operations")

if __name__ == "__main__":
    # Run the tests
    unittest.main(verbosity=2)
