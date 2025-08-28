from app import db
from datetime import datetime

class News(db.Model):
    __tablename__ = 'news'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), default='general')
    source = db.Column(db.String(100), default='Guntur Municipal Corporation')
    is_flood_related = db.Column(db.Boolean, default=False)
    published_date = db.Column(db.DateTime, default=datetime.utcnow)
    image_url = db.Column(db.String(300), nullable=True)
    external_url = db.Column(db.String(300), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'category': self.category,
            'source': self.source,
            'is_flood_related': self.is_flood_related,
            'published_date': self.published_date.isoformat() if self.published_date else None,
            'image_url': self.image_url,
            'external_url': self.external_url,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
