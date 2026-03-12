import tkinter as tk
import csv

class HistogramApp:
    def __init__(self, traffic_data, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data   # Load traffic data from CSV file
        self.date = date      # Date for genarate histigram
        self.junctions = ["Elm Avenue/Rabbit Road", "Hanley Highway/Westway"]  # Initialize junctions here
        self.root = tk.Tk()   
        self.canvas_width = 1500
        self.canvas_height = 700
        self.canvas = None  # Will hold the canvas for drawing

    def process_data(self):
        """
        Populates hourly traffic counts for each junction.
        """
        # Setup logic for the window and canvas
        self.hourly_counts = {f"{hour:02}": {junction: 0 for junction in self.junctions} for hour in range(24)}
        
        for row in self.traffic_data:
            hour = row['timeOfDay'][:2]
            junction = row['JunctionName']

            if junction in self.junctions and hour.isdigit() and 0 <= int(hour) < 24:
                self.hourly_counts[hour][junction] += 1
    
    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.root.title(f"Traffic Histogram - {self.date}")
        self.canvas = tk.Canvas(self.root, width= self.canvas_width , height= self.canvas_height , bg="white")
        self.canvas.pack()

    def draw_axes(self):
        """
        Draws the X and Y axes and their labels.
        """
        self.canvas.create_line(50, 650, self.canvas_width - 80, 650)  # X-axis
        self.canvas.create_text(self.canvas_width // 2, 680, text="Hours 00:00 to 23:00", fill="black", font=("Arial", 10)) #X-axis label
        self.canvas.create_text(20, 350, text="Number of Vehicles", fill="black", angle=90, font=("Arial", 10)) # Y-axis label
        self.canvas.create_text(self.canvas_width/2 , 20 ,text =(f"Histogram of Vehicle Frequency per hour ; {self.date}"), font = ("Arial",20) ) # Histogram Name

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        margin = 50
        bar_width = 15
        category_spacing = (self.canvas_width - 2 * margin) / len(self.hourly_counts)
        max_height = self.canvas_height - 3 * margin

        # Get the maximum value for both junctions to scale bars maximum height
        max_value = max( max(self.hourly_counts[hour]["Elm Avenue/Rabbit Road"], self.hourly_counts[hour]["Hanley Highway/Westway"]) for hour in self.hourly_counts)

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
            y_base = self.canvas_height -  margin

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
        x_place = 50  # X-cordinate
        y_place = 50  # Y-cordinate
        for junction, color in colors.items():
            self.canvas.create_rectangle(x_place, y_place - 10, x_place + 20, y_place + 10, fill=color, outline="black") # rectangle  size
            self.canvas.create_text(x_place + 30, y_place, text=junction, fill="black", anchor="w", font=("Arial", 10))  # text
            y_place += 30  # Adjust spacing between legend entries

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.setup_window()
        self.process_data()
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
        self.current_date = None

    def load_csv_file(self, file_path):
        """
        Loads a CSV file and processes its data.
        """
        try:
            with open(file_path, mode='r') as file:
                self.current_data = list(csv.DictReader(file))  #taking data from file
                print(f"Data loaded successfully from {file_path}.")
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found.")

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        self.current_data = None
        self.current_date = None

    def handle_user_interaction(self):
        """
        Handles user input for processing multiple files.
        """
        while True:
            day = validate_input("Please enter the day of the survey in the format DD: ", 1, 31)
            month = validate_input("Please enter the month of the survey in the format MM: ", 1, 12)
            year = validate_input("Please enter the year of the survey in the format YYYY: ", 2000, 2024)
            self.current_date = f"{day:02}-{month:02}-{year}"

            file_name = f"traffic_data{day:02}{month:02}{year}.csv"
            self.load_csv_file(file_name)

            if self.current_data:
                app = HistogramApp(self.current_data, self.current_date)
                app.run()

            continue_input = input("Do you want to analyze another file? (Y/N): ").strip().lower()
            if continue_input == 'n':
                print("Program terminated.")
                break

            self.clear_previous_data()


def validate_input(prompt, min_val, max_val):
    """
    Input validation for a numeric range.
    """
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"Out of range - value must lie in the range {min_val} to {max_val}.")
        except ValueError:
            print("Invalid input. Please enter integers only.")


def main():
    """
    Main loop to process files until the user decides to quit.
    """
    processor = MultiCSVProcessor ()
    processor.handle_user_interaction()


if __name__ == "__main__":  # run program
    main()
