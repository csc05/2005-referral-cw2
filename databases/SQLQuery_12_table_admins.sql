CREATE TABLE CW2.Admins (
    AdminID INT PRIMARY KEY,
    UserID INT NOT NULL,
    Role VARCHAR(50) NOT NULL CHECK (Role IN ('admin', 'user')),
    FOREIGN KEY (UserID) REFERENCES CW2.Users(UserID)
);