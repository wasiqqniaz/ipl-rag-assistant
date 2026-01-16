from langchain_core.documents import Document


# document
doc1 = Document(
    page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history. Known for his aggressive batting style and fitness, he has led the Royal Challengers Bangalore in multiple seasons.",
    metadata={"team": "Royal Challengers Bangalore", "role": "Batsman"}
)

doc2 = Document(
    page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles. He's known for his calm demeanor and ability to play big innings under pressure.",
    metadata={"team": "Mumbai Indians", "role": "Batsman"}
)

doc4 = Document(
    page_content="Jasprit Bumrah is considered one of the best fast bowlers in T20 cricket. Playing for Mumbai Indians, he is known for his yorkers and death-over expertise.",
    metadata={"team": "Mumbai Indians", "role": "Bowler"}
)

doc5 = Document(
    page_content="Ravindra Jadeja is a dynamic all-rounder who contributes with both bat and ball. Representing Chennai Super Kings, his quick fielding and match-winning performances make him a key player.",
    metadata={"team": "Chennai Super Kings", "role": "All-rounder"}
)

doc6 = Document(
    page_content="Andre Russell is a powerful all-rounder who has delivered several match-winning performances for Kolkata Knight Riders. His explosive batting and death-over bowling make him a T20 superstar.",
    metadata={"team": "Kolkata Knight Riders", "role": "All-rounder"}
)

doc7 = Document(
    page_content="Yuzvendra Chahal is a skilled leg-spinner who has been a top wicket-taker in multiple IPL seasons. Playing for Rajasthan Royals, he is known for deceiving batters with flight and variations.",
    metadata={"team": "Rajasthan Royals", "role": "Bowler"}
)

doc8 = Document(
    page_content="Faf du Plessis, captain of Royal Challengers Bangalore, is known for his composed batting and strong leadership. His consistency at the top order has brought stability to the team.",
    metadata={"team": "Royal Challengers Bangalore", "role": "Captain"}
)

# single export
documents = [doc1, doc2, doc4, doc5, doc6, doc7, doc8]

