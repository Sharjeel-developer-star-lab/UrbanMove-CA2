
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract UrbanMoveTaxi {

    address public admin;
    uint256 public bookingCount;

    enum Status {
        Booked,
        Accepted,
        Completed,
        Cancelled
    }

    struct Booking {
        address passenger;
        address driver;
        uint256 fare;
        Status status;
    }

    mapping(address => bool) public verifiedDrivers;
    mapping(uint256 => Booking) public bookings;

    // Transaction events
    event DriverRegistered(address indexed driver);

    event TaxiBooked(
        uint256 indexed bookingId,
        address indexed passenger,
        uint256 fare
    );

    event BookingAccepted(
        uint256 indexed bookingId,
        address indexed driver
    );

    event JourneyCompleted(
        uint256 indexed bookingId,
        address indexed driver,
        uint256 fare
    );

    event BookingCancelled(
        uint256 indexed bookingId,
        address indexed passenger,
        uint256 refund
    );

    // Set UrbanMove administrator
    constructor() {
        admin = msg.sender;
    }

    // Register and verify a taxi driver
    function registerDriver(address driver) public {
        require(
            msg.sender == admin,
            "Only admin can register drivers"
        );

        require(
            driver != address(0),
            "Invalid driver address"
        );

        require(
            !verifiedDrivers[driver],
            "Driver already registered"
        );

        verifiedDrivers[driver] = true;

        emit DriverRegistered(driver);
    }

    // Passenger books a taxi and deposits fare
    function bookTaxi() public payable {
        require(
            msg.value > 0,
            "Fare must be greater than zero"
        );

        bookingCount++;

        bookings[bookingCount] = Booking({
            passenger: msg.sender,
            driver: address(0),
            fare: msg.value,
            status: Status.Booked
        });

        emit TaxiBooked(
            bookingCount,
            msg.sender,
            msg.value
        );
    }

    // Verified driver accepts a booking
    function acceptBooking(uint256 bookingId) public {
        require(
            verifiedDrivers[msg.sender],
            "Driver not verified"
        );

        require(
            bookingId > 0 && bookingId <= bookingCount,
            "Invalid booking ID"
        );

        Booking storage b = bookings[bookingId];

        require(
            b.status == Status.Booked,
            "Booking not available"
        );

        require(
            msg.sender != b.passenger,
            "Cannot accept own booking"
        );

        b.driver = msg.sender;
        b.status = Status.Accepted;

        emit BookingAccepted(
            bookingId,
            msg.sender
        );
    }

    // Passenger confirms journey and releases payment
    function completeJourney(uint256 bookingId) public {
        require(
            bookingId > 0 && bookingId <= bookingCount,
            "Invalid booking ID"
        );

        Booking storage b = bookings[bookingId];

        require(
            msg.sender == b.passenger,
            "Only passenger can confirm"
        );

        require(
            b.status == Status.Accepted,
            "Booking not accepted"
        );

        b.status = Status.Completed;

        (bool success, ) =
            payable(b.driver).call{value: b.fare}("");

        require(success, "Payment failed");

        emit JourneyCompleted(
            bookingId,
            b.driver,
            b.fare
        );
    }

    // Passenger cancels booking and receives refund
    function cancelBooking(uint256 bookingId) public {
        require(
            bookingId > 0 && bookingId <= bookingCount,
            "Invalid booking ID"
        );

        Booking storage b = bookings[bookingId];

        require(
            msg.sender == b.passenger,
            "Only passenger can cancel"
        );

        require(
            b.status == Status.Booked,
            "Cannot cancel this booking"
        );

        b.status = Status.Cancelled;

        (bool success, ) =
            payable(b.passenger).call{value: b.fare}("");

        require(success, "Refund failed");

        emit BookingCancelled(
            bookingId,
            b.passenger,
            b.fare
        );
    }

    // View booking information
    function getBooking(uint256 bookingId)
        public
        view
        returns (
            address passenger,
            address driver,
            uint256 fare,
            Status status
        )
    {
        require(
            bookingId > 0 && bookingId <= bookingCount,
            "Invalid booking ID"
        );

        Booking storage b = bookings[bookingId];

        return (
            b.passenger,
            b.driver,
            b.fare,
            b.status
        );
    }

    // Check fare held by the smart contract
    function getContractBalance()
        public
        view
        returns (uint256)
    {
        return address(this).balance;
    }
}
