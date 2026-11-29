package com.cravedash.auth.unit;

import com.cravedash.auth.entity.Role;
import com.cravedash.auth.security.JwtUtils;
import io.jsonwebtoken.Claims;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import static org.junit.jupiter.api.Assertions.*;

/**
 * UNIT TEST SUITE: JwtUtils Cryptographic Functions
 * Tests generation, claims extraction, HMAC-SHA256 signature validation, and tamper-resistance.
 */
class JwtUtilsUnitTest {

    private JwtUtils jwtUtils;
    private final String secretKey = "craveDashSecretSuperKey2026SecureLongStringSoThatHmacSha256WorksProperly123";
    private final long expirationMs = 86400000L; // 24 hours

    @BeforeEach
    void setUp() {
        jwtUtils = new JwtUtils();
        ReflectionTestUtils.setField(jwtUtils, "jwtSecret", secretKey);
        ReflectionTestUtils.setField(jwtUtils, "jwtExpirationMs", expirationMs);
    }

    @Test
    @DisplayName("Unit Test: Generate token and verify valid signature")
    void testGenerateAndValidateToken_Success() {
        String token = jwtUtils.generateToken(1L, "customer@cravedash.com", "Rahul Sharma", Role.CUSTOMER);
        assertNotNull(token);
        assertTrue(token.split("\\.").length == 3, "JWT must consist of 3 Base64URL parts");
        assertTrue(jwtUtils.validateToken(token), "Token should validate with genuine secret");
    }

    @Test
    @DisplayName("Unit Test: Extract claims correctly (Subject, Role, UserId)")
    void testExtractClaims_Success() {
        String token = jwtUtils.generateToken(2L, "owner@cravedash.com", "Chef Sanjeev", Role.RESTAURANT_OWNER);

        assertEquals("owner@cravedash.com", jwtUtils.getEmailFromToken(token));
        assertEquals("RESTAURANT_OWNER", jwtUtils.getRoleFromToken(token));

        Claims claims = jwtUtils.parseClaims(token);
        assertEquals(2, ((Number) claims.get("userId")).longValue());
        assertEquals("Chef Sanjeev", claims.get("fullName"));
    }

    @Test
    @DisplayName("Unit Test: Tampered token signature must fail validation")
    void testTamperedToken_FailsValidation() {
        String token = jwtUtils.generateToken(1L, "customer@cravedash.com", "Rahul", Role.CUSTOMER);
        String tamperedToken = token.substring(0, token.length() - 5) + "ABCDE";
        assertFalse(jwtUtils.validateToken(tamperedToken), "Tampered signature must be rejected");
    }

    @Test
    @DisplayName("Unit Test: Null or empty token returns false safely")
    void testEmptyOrNullToken_ReturnsFalse() {
        assertFalse(jwtUtils.validateToken(null));
        assertFalse(jwtUtils.validateToken(""));
        assertFalse(jwtUtils.validateToken("not.a.token"));
    }
}
