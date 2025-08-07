CREATE PROCEDURE CW2.ArchiveComment
    @CommentID INT,
    @AdminID INT
AS
BEGIN
    INSERT INTO CW2.ArchivedComments (CommentID, ArchivedBy, ArchivedAt)
    VALUES (@CommentID, @AdminID, GETDATE());

    DELETE FROM CW2.Comments WHERE CommentID = @CommentID;
END;