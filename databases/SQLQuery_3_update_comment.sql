CREATE PROCEDURE CW2.UpdateComment
    @CommentID INT,
    @NewText VARCHAR(1000)
AS
BEGIN
    UPDATE CW2.Comments
    SET CommentText = @NewText,
        UpdatedAt = GETDATE()
    WHERE CommentID = @CommentID;
END;