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