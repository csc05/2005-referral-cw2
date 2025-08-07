CREATE SCHEMA CW2;

CREATE TABLE CW2.Users (
    UserID INT PRIMARY KEY,
    UserName VARCHAR(100) NOT NULL
);

CREATE TABLE CW2.Admins (
    AdminID INT PRIMARY KEY,
    UserID INT NOT NULL,
    Role VARCHAR(50) NOT NULL CHECK (Role IN ('admin', 'user')),
    FOREIGN KEY (UserID) REFERENCES CW2.Users(UserID)
);

CREATE TABLE CW2.Trails (
    TrailID INT PRIMARY KEY,
    TrailName VARCHAR(200) NOT NULL,
    Location VARCHAR(100) NOT NULL,
    Length DECIMAL(5,2) NOT NULL,
    Summary VARCHAR(500),
    Difficulty VARCHAR(20),
    Surface VARCHAR(50),
    Country VARCHAR(50) NOT NULL,
    CreatorUserID INT NOT NULL,
    FOREIGN KEY (CreatorUserID) REFERENCES CW2.Users(UserID)
);
