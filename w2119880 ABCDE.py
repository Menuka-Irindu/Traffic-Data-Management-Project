# Author:
# Date:
# Student ID:
import tkinter as tk
import csv
import os
from collections import defaultdict

# Task A: Input Validation

def validate_date_input():
    """Prompt user for a valid date in DD MM YYYY format and return formatted filename and date."""

    # Loop to ensure a valid day is entered
    while True:
        try:
            day = int(input("Please enter the day of the survey in the format DD: "))
            if not (1 <= day <= 31):    # Validate the day is in the valid range
                print("Out of range - values must be in the range 1 and 31.")
                continue
            break
        except ValueError:       # Handle non-integer inputs
            print("Invalid input. Please enter integers only.")
    
    # Loop to ensure a valid month is entered
    while True:
        try:
            month = int(input("Please enter the month of the survey in the format MM: "))
            if not (1 <= month <= 12):  # Validate the month is in the valid range
                print("Out of range - values must be in the range 1 to 12.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter integers only.")

    # Loop to ensure a valid year is entered
    while True:
        try:
            year = int(input("Please enter the year of the survey in the format YYYY: "))
            if not (2000 <= year <= 2024):  # Validate the year is within the specified range
                print("Out of range - values must range from 2000 to 2024.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter integers only.")

    # Format the date into a filename and selected date
    return f"traffic_data{day:02d}{month:02d}{year}.csv", f"{day:02d}{month:02d}{year}"

def validate_continue_input():
    """Prompt user to decide whether to load another dataset."""
    while True:
        continue_input = input("Do you need to read another file (Y/N): ").strip().lower()
        if continue_input in {"y", "n"}:    # Ensure input is either 'y' or 'n'
            return continue_input == "y"
        print("Invalid input. Please enter Y or N.")

# Task B: Processed Outcomes
class HistogramApp:
    def __init__(self, hourly_counts, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.hourly_counts = hourly_counts  # Load hourly traffic counts
        self.date = date  # Date for histogram
        self.junctions = ["Elm Avenue/Rabbit Road", "Hanley Highway/Westway"]  # Initialize junctions here
        self.root = tk.Tk()   
        self.canvas_width = 1500
        self.canvas_height = 700
        self.canvas = None  # Will hold the canvas for drawing

    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.root.title(f"Traffic Histogram - {self.date}")
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="white")
        self.canvas.pack()

    def draw_axes(self):
        """
        Draws the X and Y axes and their labels.
        """
        self.canvas.create_line(50, 650, self.canvas_width - 80, 650)  # X-axis
        self.canvas.create_text(self.canvas_width // 2, 680, text="Hours 00:00 to 23:00", fill="black", font=("Arial", 10))
        self.canvas.create_text(20, 350, text="Number of Vehicles", fill="black", angle=90, font=("Arial", 10))
        self.canvas.create_text(self.canvas_width / 2, 20, text=(f"Histogram of Vehicle Frequency per hour; {self.date}"), font=("Arial", 20))

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        margin = 50
        bar_width = 15
        category_spacing = (self.canvas_width - 2 * margin) / len(self.hourly_counts)
        max_height = self.canvas_height - 3 * margin

        # Get the maximum value for both junctions to scale bars proportionally
        max_value = max(max(self.hourly_counts[hour]["Elm Avenue/Rabbit Road"], self.hourly_counts[hour]["Hanley Highway/Westway"]) for hour in self.hourly_counts) or 1

        # Draw bars
        for i, (hour, values) in enumerate(self.hourly_counts.items()):
            # Calculate x-coordinates for the bars of each category
            start = margin + i * category_spacing  
            bar1_start = start
            bar1_end = bar1_start + bar_width
            bar2_start = bar1_end
            bar2_end = bar2_start + bar_width

            # Calculate heights for both bars
            bar1_height = (values["Elm Avenue/Rabbit Road"] / max_value) * max_height
            bar2_height = (values["Hanley Highway/Westway"] / max_value) * max_height
            y_base = self.canvas_height - margin

            # Draw the first bar (for "Elm Avenue/Rabbit Road")
            self.canvas.create_rectangle(bar1_start, y_base - bar1_height, bar1_end, y_base, fill="#90EE90")
            self.canvas.create_text(bar1_start + bar_width / 2, y_base - bar1_height - 10, text=str(values["Elm Avenue/Rabbit Road"]), fill="black")

            # Draw the second bar (for "Hanley Highway/Westway")
            self.canvas.create_rectangle(bar2_start, y_base - bar2_height, bar2_end, y_base, fill="sky blue")
            self.canvas.create_text(bar2_start + bar_width / 2, y_base - bar2_height - 10, text=str(values["Hanley Highway/Westway"]), fill="black")

            # Add label for the hour
            self.canvas.create_text((bar1_start + bar2_end) / 2, y_base + 15, text=hour, fill="black")

    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        colors = {"Elm Avenue/Rabbit Road": "#90EE90", "Hanley Highway/Westway": "sky blue"}
        x_place = 50
        y_place = 50
        for junction, color in colors.items():
            self.canvas.create_rectangle(x_place, y_place - 10, x_place + 20, y_place + 10, fill=color, outline="black")
            self.canvas.create_text(x_place + 30, y_place, text=junction, fill="black", anchor="w", font=("Arial", 10))
            y_place += 30  # Adjust spacing between legend entries

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.setup_window()
        self.draw_axes()
        self.draw_histogram()
        self.add_legend()  # Add legend to the histogram
        self.root.mainloop()

class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.current_data = None
        self.traffic_data = None

    def load_csv_file(self, file_path):
        """
        Loads a CSV file and processes its data.
        """
        try:
            with open(file_path, mode="r") as file:
                self.traffic_data = list(csv.DictReader(file))
                if not self.traffic_data:
                    print("The file is empty or contains no valid rows.")
                else:
                    print(f"Data loaded successfully from {file_path}.")
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")
            self.traffic_data = None

    def process_files(self, file_path, selected_date):
        self.load_csv_file(file_path)

        if self.traffic_data:
            # Calculate hourly counts
            hourly_counts = defaultdict(lambda: defaultdict(int))
            for row in self.traffic_data:
                hour = row.get("timeOfDay", "00:00")[:2]
                junction = row.get("JunctionName", "Unknown")
                hourly_counts[hour][junction] += 1

            # Save outcomes to a text file
            outcomes = self.process_csv_data(file_path)
            self.save_results_to_file(outcomes)
            self.display_results_in_terminal(outcomes)
            # Display the histogram
            app = HistogramApp(hourly_counts, selected_date)
            app.run()
        else:
            print("No valid traffic data found.")

    def process_csv_data(self, file_path):
        """
        Process the CSV data and calculate various statistics.
        """
        # Initialize counters and data structures
        total_vehicles = 0
        total_trucks = 0
        total_electric_vehicles = 0
        two_wheeled_vehicles = 0
        elm_north_buses = 0
        elm_scooters = 0
        no_turn_vehicles = 0
        total_bicycles = 0
        over_speed_vehicles = 0
        elm_avenue_vehicles = 0
        hanley_high_vehicles = 0
        hanley_peak_vehicles = defaultdict(int)
        rain_hours = set()

        try:
            with open(file_path, mode="r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    total_vehicles += 1
                    vehicle_type = row.get("VehicleType", "").lower()
                    electric = row.get("elctricHybrid", "").lower() == "true"
                    junction = row.get("JunctionName", "").lower()
                    direction_out = row.get("travel_Direction_out", "").lower()
                    direction_in = row.get("travel_Direction_in", "").lower()
                    vehicle_speed = int(row.get("VehicleSpeed", 0))
                    speed_limit = int(row.get("JunctionSpeedLimit", 0))
                    rain_condition = row.get("Weather_Conditions", "").lower()
                    hour = row.get("timeOfDay", "").split(":")[0]

                    # Vehicle Type Counting
                    if vehicle_type == "truck":
                        total_trucks += 1
                    if electric:
                        total_electric_vehicles += 1
                    if vehicle_type in {"bicycle", "scooter", "motorcycle"}:
                        two_wheeled_vehicles += 1
                    if vehicle_type == "bicycle":
                        total_bicycles += 1

                    # Junction and Direction Logic
                    if junction == "elm avenue/rabbit road":
                        elm_avenue_vehicles += 1
                        if vehicle_type == "bus" and direction_out == "n":
                            elm_north_buses += 1
                        if vehicle_type == "scooter" :
                            elm_scooters += 1
                    if direction_in == direction_out:
                        no_turn_vehicles += 1
                    if vehicle_speed > speed_limit:
                        over_speed_vehicles += 1

                    # Hanley Peak Hours
                if junction == "hanley highway/westway":
                    hanley_high_vehicles += 1
                    hanley_peak_vehicles[hour] += 1

                    # Rain Conditions
                    if rain_condition in {"light rain", "heavy rain"}:
                        rain_hours.add(row.get("timeOfDay", "00:00")[:2])

            # Calculations
            truck_percentage = round((total_trucks / total_vehicles)) * 100 if total_vehicles else 0
            avg_bicycles_per_hour = round(total_bicycles / 24)
            hanley_high_peak = max(hanley_peak_vehicles.values(), default=0)
            hanley_high_peak_hours = [
                f"Between {hour}:00 and {int(hour) + 1}:00"
                for hour, count in hanley_peak_vehicles.items() if count == hanley_high_peak
            ]
            elm_scooters_percentage = round(( elm_scooters / elm_avenue_vehicles)) * 100 if total_vehicles else 0
            

            # Return a summary of the outcomes
            return {
                "Data file selected is": file_path,
                "The total number of vehicles recorded for this date is": total_vehicles,
                "The total number of trucks recorded for this date is": total_trucks,
                "The total number of electric vehicles for this date": total_electric_vehicles,
                "The total number of two-wheeled vehicles for this date is": two_wheeled_vehicles,
                "The total number of Busses leaving Elm Avenue/Rabbit Road heading North": elm_north_buses,
                "The total number of Vehicles through both junction not turning left or right": no_turn_vehicles,
                "The percentage of total vehicles recorded that are trucks for this date": truck_percentage,
                "The average number of Bikes per hour for this date": avg_bicycles_per_hour,
                "The total number of vehicles recorded as over the speed limit for this date is": over_speed_vehicles,
                "The total number of vehicles recorded through Elm Avenue/Rabbit Road Junction": elm_avenue_vehicles,
                "The total number of vehicles recorded through Hanley Highway/Westway": hanley_high_vehicles,
                "The percentage of total vehicle recorded through Elm Avenue/Rabbit Road scooters for this date": elm_scooters_percentage,
                "The highest number of vehicles in an hour on Hanley Highway/Westway is": hanley_high_peak,
                "The most vehicles through Hanley Highway/Westway were recorded between": hanley_high_peak_hours,
                "The number of hours of rain for this date is": len(rain_hours),
            }
        except FileNotFoundError:
            print(f"Error: File {file_path} not found.")
            return {}

    def save_results_to_file(self, outcomes, file_name="results.txt"):
        """
        Save results to a text file.
        """
        with open(file_name, "a") as file:
            for key, value in outcomes.items():
                file.write(f"{key}: {value}\n")
            file.write("*" * 60 + "\n")

    def display_results_in_terminal(self, outcomes):
        """
        Display the results in the terminal.
        """
        print("\n--- Results ---")
        for key, value in outcomes.items():
            print(f"{key}: {value}")
        print("*" * 60 + "\n")

# Main program loop
def main():
    """Main program loop."""
    processor = MultiCSVProcessor()

    while True:
        # Validate date input and fetch the CSV file
        file_path, selected_date = validate_date_input()

        try:
            # Process the file and display the histogram
            processor.process_files(file_path, selected_date)
        except FileNotFoundError:
            print("File not found for the entered date.")

        if not validate_continue_input():
            print("Exiting program. Goodbye!")
            break

# Entry point for the script
if __name__ == "__main__":
    main()
