import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


class AttendanceAnalyzer:

    def __init__(self, root):

        self.root = root
        self.root.title("Employee Attendance & Productivity Analyzer")
        self.root.geometry("1400x750")
        self.root.configure(bg="#1e1e1e")

        # ================= TITLE =================
        title = tk.Label(
            root,
            text="Employee Attendance & Productivity Analyzer",
            font=("Arial", 22, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        title.pack(pady=15)

        # ================= SEARCH FRAME =================
        search_frame = tk.Frame(root, bg="#1e1e1e")
        search_frame.pack(pady=5)

        search_label = tk.Label(
            search_frame,
            text="Search Employee:",
            bg="#1e1e1e",
            fg="white",
            font=("Arial", 11, "bold")
        )
        search_label.pack(side=tk.LEFT, padx=5)

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)

        search_btn = tk.Button(
            search_frame,
            text="Search",
            command=self.search_employee,
            bg="#9C27B0",
            fg="white",
            font=("Arial", 10, "bold")
        )
        search_btn.pack(side=tk.LEFT, padx=5)

        reset_btn = tk.Button(
            search_frame,
            text="Reset",
            command=self.reset_data,
            bg="#607D8B",
            fg="white",
            font=("Arial", 10, "bold")
        )
        reset_btn.pack(side=tk.LEFT, padx=5)

        # ================= BUTTON FRAME =================
        button_frame = tk.Frame(root, bg="#1e1e1e")
        button_frame.pack(pady=15)

        upload_btn = tk.Button(
            button_frame,
            text="Upload CSV",
            command=self.upload_csv,
            bg="#4CAF50",
            fg="white",
            width=15,
            font=("Arial", 11, "bold")
        )
        upload_btn.grid(row=0, column=0, padx=10)

        analytics_btn = tk.Button(
            button_frame,
            text="Generate Analytics",
            command=self.generate_analytics,
            bg="#2196F3",
            fg="white",
            width=18,
            font=("Arial", 11, "bold")
        )
        analytics_btn.grid(row=0, column=1, padx=10)

        chart_btn = tk.Button(
            button_frame,
            text="Weekly Trends",
            command=self.show_weekly_trends,
            bg="#FF9800",
            fg="white",
            width=15,
            font=("Arial", 11, "bold")
        )
        chart_btn.grid(row=0, column=2, padx=10)

        pie_btn = tk.Button(
            button_frame,
            text="Attendance Pie Chart",
            command=self.show_attendance_pie_chart,
            bg="#E91E63",
            fg="white",
            width=20,
            font=("Arial", 11, "bold")
        )
        pie_btn.grid(row=0, column=3, padx=10)

        report_btn = tk.Button(
            button_frame,
            text="Download Report",
            command=self.download_report,
            bg="#9C27B0",
            fg="white",
            width=18,
            font=("Arial", 11, "bold")
        )
        report_btn.grid(row=0, column=4, padx=10)

        # ================= DASHBOARD =================
        dashboard_frame = tk.Frame(root, bg="#1e1e1e")
        dashboard_frame.pack(pady=10)

        self.total_emp_label = tk.Label(
            dashboard_frame,
            text="Total Employees: 0",
            bg="#333",
            fg="white",
            width=25,
            height=2,
            font=("Arial", 11, "bold")
        )
        self.total_emp_label.grid(row=0, column=0, padx=10)

        self.avg_prod_label = tk.Label(
            dashboard_frame,
            text="Average Productivity: 0%",
            bg="#333",
            fg="white",
            width=25,
            height=2,
            font=("Arial", 11, "bold")
        )
        self.avg_prod_label.grid(row=0, column=1, padx=10)

        self.late_label = tk.Label(
            dashboard_frame,
            text="Total Late Arrivals: 0",
            bg="#333",
            fg="white",
            width=25,
            height=2,
            font=("Arial", 11, "bold")
        )
        self.late_label.grid(row=0, column=2, padx=10)

        # ================= TABLE =================
        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Treeview",
            background="#2e2e2e",
            foreground="white",
            rowheight=25,
            fieldbackground="#2e2e2e"
        )

        style.configure(
            "Treeview.Heading",
            background="#444",
            foreground="white",
            font=("Arial", 10, "bold")
        )

        self.tree = ttk.Treeview(root)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        self.df = None
        self.analytics_df = None

    # ================= UPLOAD CSV =================
    def upload_csv(self):

        file_path = filedialog.askopenfilename(
            filetypes=[("CSV Files", "*.csv")]
        )

        if not file_path:
            return

        try:
            self.df = pd.read_csv(file_path)

            messagebox.showinfo(
                "Success",
                "CSV Uploaded Successfully"
            )

            self.display_data(self.df)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= WORKING HOURS =================
    def calculate_working_hours(self, check_in, check_out):

        fmt = "%H:%M"

        in_time = datetime.strptime(check_in, fmt)
        out_time = datetime.strptime(check_out, fmt)

        diff = out_time - in_time

        return round(diff.seconds / 3600, 2)

    # ================= GENERATE ANALYTICS =================
    def generate_analytics(self):

        if self.df is None:
            messagebox.showwarning(
                "Warning",
                "Please upload CSV first"
            )
            return

        df = self.df.copy()

        # ================= WORKING HOURS =================
        df["Working Hours"] = df.apply(
            lambda row: self.calculate_working_hours(
                row["Check In"],
                row["Check Out"]
            ),
            axis=1
        )

        # ================= LATE ARRIVAL =================
        df["Late Arrival"] = df["Check In"].apply(
            lambda x: "Yes" if x > "09:15" else "No"
        )

        # ================= SMART PRODUCTIVITY =================

        # Task Completion %
        df["Task Completion %"] = round(
            (
                df["Tasks Completed"]
                / df["Tasks Assigned"]
            ) * 100,
            2
        )

        # Quality %
        df["Quality %"] = round(
            (
                df["Quality Score"] / 10
            ) * 100,
            2
        )

        # On-Time %
        df["On-Time %"] = round(
            (
                df["On-Time Tasks"]
                / df["Total Tasks"]
            ) * 100,
            2
        )

        # Accuracy %
        df["Accuracy %"] = round(
            100 - df["Error Percentage"],
            2
        )

        # Attendance Score
        df["Attendance Score"] = round(
            (
                df["Working Hours"] / 9
            ) * 100,
            2
        )

        # ================= FINAL PRODUCTIVITY SCORE =================
        df["Productivity Score"] = round(
            (
                0.30 * df["Task Completion %"] +
                0.30 * df["Quality %"] +
                0.20 * df["On-Time %"] +
                0.10 * df["Accuracy %"] +
                0.10 * df["Attendance Score"]
            ),
            2
        )

        # ================= PERFORMANCE CATEGORY =================
        df["Performance"] = df["Productivity Score"].apply(
            lambda x:
            "Excellent" if x >= 85 else
            "Good" if x >= 70 else
            "Average" if x >= 50 else
            "Needs Improvement"
        )

        # ================= SUMMARY =================
        attendance_summary = df.groupby(
            ["Employee ID", "Employee Name"]
        ).agg({
            "Working Hours": "mean",
            "Late Arrival": lambda x: (x == "Yes").sum(),
            "Productivity Score": "mean",
            "Performance": "first",
            "Date": "count"
        }).reset_index()

        attendance_summary.rename(columns={
            "Working Hours": "Average Working Hours",
            "Late Arrival": "Late Arrivals",
            "Productivity Score": "Average Productivity",
            "Date": "Attendance Days"
        }, inplace=True)

        # ================= ATTENDANCE % =================
        total_days = df["Date"].nunique()

        attendance_summary["Attendance %"] = round(
            (
                attendance_summary["Attendance Days"]
                / total_days
            ) * 100,
            2
        )

        # ================= ALERTS =================
        attendance_summary["Alert"] = attendance_summary[
            "Late Arrivals"
        ].apply(
            lambda x: "Warning" if x >= 2 else "Good"
        )

        self.analytics_df = attendance_summary

        self.display_data(attendance_summary)

        # ================= DASHBOARD =================
        total_employees = attendance_summary[
            "Employee ID"
        ].nunique()

        avg_productivity = round(
            attendance_summary[
                "Average Productivity"
            ].mean(),
            2
        )

        total_late = attendance_summary[
            "Late Arrivals"
        ].sum()

        self.total_emp_label.config(
            text=f"Total Employees: {total_employees}"
        )

        self.avg_prod_label.config(
            text=f"Average Productivity: {avg_productivity}%"
        )

        self.late_label.config(
            text=f"Total Late Arrivals: {total_late}"
        )

        # ================= TOP PERFORMER =================
        best_employee = attendance_summary.loc[
            attendance_summary[
                "Average Productivity"
            ].idxmax()
        ]

        messagebox.showinfo(
            "Top Performer",
            f"Top Employee: "
            f"{best_employee['Employee Name']}\n\n"
            f"Productivity: "
            f"{best_employee['Average Productivity']}%\n\n"
            f"Performance: "
            f"{best_employee['Performance']}"
        )

    # ================= DISPLAY DATA =================
    def display_data(self, dataframe):

        self.tree.delete(*self.tree.get_children())

        self.tree["column"] = list(dataframe.columns)
        self.tree["show"] = "headings"

        for column in dataframe.columns:

            self.tree.heading(column, text=column)

            self.tree.column(column, width=150)

        rows = dataframe.to_numpy().tolist()

        for row in rows:
            self.tree.insert("", "end", values=row)

    # ================= SEARCH =================
    def search_employee(self):

        if self.df is None:
            return

        keyword = self.search_entry.get().lower()

        filtered = self.df[
            self.df["Employee Name"]
            .str.lower()
            .str.contains(keyword)
        ]

        self.display_data(filtered)

    # ================= RESET =================
    def reset_data(self):

        if self.df is not None:
            self.display_data(self.df)

    # ================= WEEKLY TRENDS =================
    def show_weekly_trends(self):

        if self.analytics_df is None:

            messagebox.showwarning(
                "Warning",
                "Generate analytics first"
            )
            return

        plt.figure(figsize=(10, 5))

        plt.bar(
            self.analytics_df["Employee Name"],
            self.analytics_df["Average Productivity"]
        )

        plt.xlabel("Employee")

        plt.ylabel("Average Productivity")

        plt.title("Employee Productivity Trends")

        plt.xticks(rotation=20)

        plt.tight_layout()

        plt.savefig("weekly_trends.png")

        plt.show()

    # ================= PIE CHART =================
    def show_attendance_pie_chart(self):

        if self.analytics_df is None:

            messagebox.showwarning(
                "Warning",
                "Generate analytics first"
            )
            return

        plt.figure(figsize=(7, 7))

        plt.pie(
            self.analytics_df["Attendance %"],
            labels=self.analytics_df["Employee Name"],
            autopct="%1.1f%%"
        )

        plt.title("Employee Attendance Distribution")

        plt.savefig("attendance_pie_chart.png")

        plt.show()

    # ================= DOWNLOAD REPORT =================
    def download_report(self):

        if self.analytics_df is None:

            messagebox.showwarning(
                "Warning",
                "Generate analytics first"
            )
            return

        save_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )

        if save_path:

            self.analytics_df.to_csv(
                save_path,
                index=False
            )

            messagebox.showinfo(
                "Success",
                "Report Downloaded Successfully"
            )


# ================= MAIN =================
if __name__ == "__main__":

    root = tk.Tk()

    app = AttendanceAnalyzer(root)

    root.mainloop()