from shiny import App, render, ui
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('summative/Data-Science-Summative/clean_data.csv')

app_ui = ui.page_fluid(
    ui.panel_title("Attendance Rate Dashboard", "Attendance App"),
    ui.input_select('module_name', "Select a module:", list(df['Module Name'].unique())),
    ui.output_plot('attendance_plot')
)

def server(input, output, session):
    @output()
    @render.plot
    def attendance_plot():
        module = input.module_name()
        module_df = df[df['Module Name'] == module]
        attendance_rate = module_df.groupby('Date')['Attended'].mean().reset_index(name='Average Attendance')
        plt.figure(figsize=(10, 6))
        plt.plot(attendance_rate['Date'], attendance_rate['Average Attendance'], marker='o')
        plt.title(f"Attendance Rate Over Time for {module}")
        plt.xlabel("Date")
        plt.ylabel("Average Attendance Rate")
        plt.grid(True)
        plt.tight_layout()

app = App(app_ui, server)
