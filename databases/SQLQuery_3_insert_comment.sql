CREATE PROCEDURE CW2.InsertComment
    @TrailID INT,
    @UserID INT,
    @CommentText VARCHAR(1000)
AS
BEGIN
    INSERT INTO CW2.Comments (TrailID, UserID, CommentText, CreatedAt)
    VALUES (@TrailID, @UserID, @CommentText, GETDATE());
END;