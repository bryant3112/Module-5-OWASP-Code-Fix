app.get('/profile/:userId', async (req, res) => {
    if (!req.user) {
        return res.status(401).send('Unauthorized');
    }

    if (String(req.user.id) !== req.params.userId) {
        return res.status(403).send('Access denied');
    }

    try {
        const user = await User.findById(req.params.userId)
            .select('username');

        if (!user) {
            return res.status(404).send('User not found');
        } 
        
        res.json(user);
    } catch (err) {
        res.status(500).send('Server error');
    }
});    
   