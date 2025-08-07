CREATE TABLE CW2.ArchivedComments (
    ArchiveID INT PRIMARY KEY,
    CommentID INT NOT NULL,
    ArchivedBy INT NOT NULL,
    ArchivedAt DATETIME NOT NULL DEFAULT GETDATE(),
    FOREIGN KEY (CommentID) REFERENCES CW2.Comments(CommentID),
    FOREIGN KEY (ArchivedBy) REFERENCES CW2.Admins(AdminID)
);