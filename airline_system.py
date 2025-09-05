import os
from datetime import datetime

class AirlineSystem:
    def __init__(self):
        self.flights = {}
        self.bookings = {}
        self.cancellations = {}
        self.load_flights()
        self.load_bookings()
        self.load_cancellations()
    
    def load_flights(self):
        """Read flight data from flights.txt file"""
        try:
            with open('flights.txt', 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:  # Skip empty lines
                        parts = line.split(',')
                        if len(parts) == 4:
                            flight_no, origin, destination, seats = parts
                            try:
                                self.flights[flight_no] = {
                                    'origin': origin,
                                    'destination': destination,
                                    'seats': int(seats)
                                }
                            except ValueError:
                                print(f"Warning: Invalid seat count for flight {flight_no}")
                        else:
                            print(f"Warning: Invalid data format in line: {line}")
        except FileNotFoundError:
            print("Error: flights.txt file not found. Starting with no flights.")
        except Exception as e:
            print(f"Error reading flights.txt: {e}")
    
    def load_bookings(self):
        """Load existing bookings from file"""
        try:
            with open('bookings.txt', 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        parts = line.split(',')
                        if len(parts) >= 3:
                            booking_id = parts[0]
                            self.bookings[booking_id] = {
                                'flight_no': parts[1],
                                'passenger': parts[2],
                                'date': parts[3] if len(parts) > 3 else datetime.now().strftime("%Y-%m-%d")
                            }
        except FileNotFoundError:
            print("No existing bookings found. Starting fresh.")
        except Exception as e:
            print(f"Error reading bookings.txt: {e}")
    
    def load_cancellations(self):
        """Load existing cancellations from file"""
        try:
            with open('cancellations.txt', 'r') as file:
                for line in file:
                    line = line.strip()
                    if line:
                        parts = line.split(',')
                        if len(parts) >= 3:
                            cancel_id = parts[0]
                            self.cancellations[cancel_id] = {
                                'booking_id': parts[1],
                                'date': parts[2]
                            }
        except FileNotFoundError:
            print("No existing cancellations found.")
        except Exception as e:
            print(f"Error reading cancellations.txt: {e}")
    
    def display_flights(self):
        """Display all available flights"""
        print("\nAvailable Flights:")
        print("Flight No.\tOrigin\t\tDestination\tAvailable Seats")
        print("-" * 60)
        for flight_no, details in self.flights.items():
            print(f"{flight_no}\t\t{details['origin']}\t\t{details['destination']}\t\t{details['seats']}")
    
    def book_ticket(self):
        """Book a new ticket"""
        self.display_flights()
        
        flight_no = input("\nEnter flight number: ").strip()
        if flight_no not in self.flights:
            print("Error: Invalid flight number.")
            return
        
        if self.flights[flight_no]['seats'] <= 0:
            print("Error: No seats available on this flight.")
            return
        
        passenger_name = input("Enter passenger name: ").strip()
        if not passenger_name:
            print("Error: Passenger name cannot be empty.")
            return
        
        # Generate a unique booking ID
        booking_id = f"B{len(self.bookings) + 1:04d}"
        
        # Update flight seats
        self.flights[flight_no]['seats'] -= 1
        
        # Add to bookings
        booking_date = datetime.now().strftime("%Y-%m-%d")
        self.bookings[booking_id] = {
            'flight_no': flight_no,
            'passenger': passenger_name,
            'date': booking_date
        }
        
        # Save to file
        try:
            with open('bookings.txt', 'a') as file:
                file.write(f"{booking_id},{flight_no},{passenger_name},{booking_date}\n")
            print(f"Booking successful! Your booking ID is: {booking_id}")
        except Exception as e:
            print(f"Error saving booking: {e}")
            # Revert the seat count if saving failed
            self.flights[flight_no]['seats'] += 1
            del self.bookings[booking_id]
    
    def cancel_ticket(self):
        """Cancel an existing booking"""
        if not self.bookings:
            print("No bookings to cancel.")
            return
        
        print("\nCurrent Bookings:")
        print("Booking ID\tFlight No.\tPassenger")
        print("-" * 40)
        for booking_id, details in self.bookings.items():
            print(f"{booking_id}\t{details['flight_no']}\t\t{details['passenger']}")
        
        booking_id = input("\nEnter booking ID to cancel: ").strip()
        if booking_id not in self.bookings:
            print("Error: Invalid booking ID.")
            return
        
        # Get booking details
        booking = self.bookings[booking_id]
        flight_no = booking['flight_no']
        
        # Update flight seats
        self.flights[flight_no]['seats'] += 1
        
        # Add to cancellations
        cancel_id = f"C{len(self.cancellations) + 1:04d}"
        cancel_date = datetime.now().strftime("%Y-%m-%d")
        self.cancellations[cancel_id] = {
            'booking_id': booking_id,
            'date': cancel_date
        }
        
        # Remove from bookings
        del self.bookings[booking_id]
        
        # Save cancellation to file
        try:
            with open('cancellations.txt', 'a') as file:
                file.write(f"{cancel_id},{booking_id},{cancel_date}\n")
            
            # Update bookings file
            with open('bookings.txt', 'w') as file:
                for bid, details in self.bookings.items():
                    file.write(f"{bid},{details['flight_no']},{details['passenger']},{details['date']}\n")
            
            print("Cancellation successful!")
        except Exception as e:
            print(f"Error saving cancellation: {e}")
            # Revert changes if saving failed
            self.flights[flight_no]['seats'] -= 1
            self.bookings[booking_id] = booking
            del self.cancellations[cancel_id]
    
    def generate_report(self):
        """Generate a daily report"""
        try:
            with open('report.txt', 'w') as file:
                file.write("AIRLINE RESERVATION SYSTEM - DAILY REPORT\n")
                file.write(f"Report generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                file.write("=" * 60 + "\n\n")
                
                # Flight status
                file.write("FLIGHT STATUS:\n")
                file.write("Flight No.\tOrigin\t\tDestination\tAvailable Seats\n")
                file.write("-" * 60 + "\n")
                for flight_no, details in self.flights.items():
                    file.write(f"{flight_no}\t\t{details['origin']}\t\t{details['destination']}\t\t{details['seats']}\n")
                file.write("\n")
                
                # Bookings
                file.write(f"BOOKINGS ({len(self.bookings)} total):\n")
                file.write("Booking ID\tFlight No.\tPassenger\tDate\n")
                file.write("-" * 60 + "\n")
                for booking_id, details in self.bookings.items():
                    file.write(f"{booking_id}\t{details['flight_no']}\t\t{details['passenger']}\t\t{details['date']}\n")
                file.write("\n")
                
                # Cancellations
                file.write(f"CANCELLATIONS ({len(self.cancellations)} total):\n")
                file.write("Cancel ID\tBooking ID\tDate\n")
                file.write("-" * 60 + "\n")
                for cancel_id, details in self.cancellations.items():
                    file.write(f"{cancel_id}\t{details['booking_id']}\t\t{details['date']}\n")
                
            print("Daily report generated successfully: report.txt")
        except Exception as e:
            print(f"Error generating report: {e}")
    
    def find_flights_to_destination(self, destination, flights=None, results=None, index=0):
        """Recursive function to find all flights to a given destination"""
        if flights is None:
            flights = list(self.flights.values())
        if results is None:
            results = []
        
        # Base case: processed all flights
        if index >= len(flights):
            return results
        
        # Check if current flight matches the destination
        if flights[index]['destination'].lower() == destination.lower():
            # Find the flight number for this flight
            for fno, details in self.flights.items():
                if details == flights[index]:
                    results.append(fno)
                    break
        
        # Recursive call for next flight
        return self.find_flights_to_destination(destination, flights, results, index + 1)
    
    def search_flights(self):
        """Search for flights to a destination"""
        destination = input("Enter destination to search: ").strip()
        if not destination:
            print("Error: Destination cannot be empty.")
            return
        
        results = self.find_flights_to_destination(destination)
        
        if results:
            print(f"\nFlights to {destination}:")
            for flight_no in results:
                details = self.flights[flight_no]
                print(f"{flight_no}: {details['origin']} to {details['destination']} ({details['seats']} seats available)")
        else:
            print(f"No flights found to {destination}.")

def main():
    """Main function to run the airline system"""
    system = AirlineSystem()
    
    while True:
        print("\nAIRLINE RESERVATION AND TICKETING SYSTEM")
        print("1. Display available flights")
        print("2. Book a ticket")
        print("3. Cancel a booking")
        print("4. Search flights by destination")
        print("5. Generate daily report")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            system.display_flights()
        elif choice == '2':
            system.book_ticket()
        elif choice == '3':
            system.cancel_ticket()
        elif choice == '4':
            system.search_flights()
        elif choice == '5':
            system.generate_report()
        elif choice == '6':
            print("Thank you for using the Airline Reservation System!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()