app.get('/user', async (req,  res) => {
    const username = req.query.username;

    if (typeof username !== 'string' ||
        !/^[a-zA-Z0-9_]{1, 50}$/.test(username)) {
        return res.status(400).send('Invalid username');
        
    }
    
    try {
        const user = await dbugger.collection('users').findOne(
            { username: username },
            { projection: { username: 1, _id: 0 } }
        );

        if (!user) {
            return res.status(404).send('User not found');
        }
        
        res.json(user);
    } catch (err) {
        res.status(500).send('Server error');
    }
});