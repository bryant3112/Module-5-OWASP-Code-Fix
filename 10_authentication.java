import java.security.MessageDigest;
import java.util.Base64;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

class SecureAuthentication {

    public boolean verifyPassword(String password,
            String storedHash) throws Exception {

        String[] parts = storedHash.split(":");
        
        if (parts.length != 2) {
            return false;
        }

        byte[] salt = Base64.getDecoder().decode(parts[0]);
        byte[] expected = Base64.getDecoder().decode(parts[1]);

        PBEKeySpec spec = new PBEKeySpec(
            password.toCharArray(),
            salt,
            600000,
            256
        );

        byte[] actual = SecretKeyFactory
            .getInstance("PBKDF2WithHmacSHA256")
            .generateSecret(spec)
            .getEncoded();

            spec.clearPassword();

            return MessageDigest.isEqual(actual, expected);
        }
}