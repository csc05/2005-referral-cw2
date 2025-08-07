CREATE VIEW CW2.View_Comments AS
SELECT 
    c.CommentID,
    c.TrailID,
    c.UserID,
    u.UserName,
    t.TrailName,
    c.CommentText,
    c.CreatedAt,
    c.UpdatedAt
FROM CW2.Comments c
JOIN CW2.Users u ON c.UserID = u.UserID
JOIN CW2.Trails t ON c.TrailID = t.TrailID;