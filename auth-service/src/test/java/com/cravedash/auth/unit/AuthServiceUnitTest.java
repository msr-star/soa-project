package com.cravedash.auth.unit;

import com.cravedash.auth.dto.AuthResponse;
import com.cravedash.auth.dto.LoginRequest;
import com.cravedash.auth.dto.RegisterRequest;
import com.cravedash.auth.entity.Role;
import com.cravedash.auth.entity.User;
import com.cravedash.auth.repository.UserRepository;
import com.cravedash.auth.security.JwtUtils;
import com.cravedash.auth.service.AuthService;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.*;

/**
 * UNIT TEST SUITE: AuthService Isolated Business Logic Tests
 * Tests registration, login, BCrypt password matching, role validation, and forgot-password recovery.
 */
@ExtendWith(MockitoExtension.class)
class AuthServiceUnitTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private PasswordEncoder passwordEncoder;

    private JwtUtils jwtUtils;

    private AuthService authService;

    @org.junit.jupiter.api.BeforeEach
    void setUp() {
        jwtUtils = new JwtUtils();
        org.springframework.test.util.ReflectionTestUtils.setField(jwtUtils, "jwtSecret", "craveDashSecretSuperKey2026SecureLongStringSoThatHmacSha256WorksProperly123");
        org.springframework.test.util.ReflectionTestUtils.setField(jwtUtils, "jwtExpirationMs", 86400000L);
        authService = new AuthService(userRepository, passwordEncoder, jwtUtils);
    }

    @Test
    @DisplayName("Unit Test: Successful user registration returns JWT AuthResponse")
    void testRegister_Success() {
        RegisterRequest req = new RegisterRequest("test@cravedash.com", "Password@123", "Test User", Role.CUSTOMER, null);
        when(userRepository.existsByEmail("test@cravedash.com")).thenReturn(false);
        when(passwordEncoder.encode("Password@123")).thenReturn("encoded_pass");

        User savedUser = new User("test@cravedash.com", "encoded_pass", "Test User", Role.CUSTOMER);
        savedUser.setId(10L);
        when(userRepository.save(any(User.class))).thenReturn(savedUser);

        AuthResponse res = authService.register(req);

        assertNotNull(res);
        assertNotNull(res.getToken());
        assertTrue(jwtUtils.validateToken(res.getToken()));
        assertEquals("test@cravedash.com", res.getEmail());
        assertEquals(Role.CUSTOMER, res.getRole());
        verify(userRepository, times(1)).save(any(User.class));
    }

    @Test
    @DisplayName("Unit Test: Registration rejects duplicate email")
    void testRegister_DuplicateEmail_ThrowsException() {
        RegisterRequest req = new RegisterRequest("duplicate@cravedash.com", "Pass123", "Test", Role.CUSTOMER, null);
        when(userRepository.existsByEmail("duplicate@cravedash.com")).thenReturn(true);

        assertThrows(IllegalArgumentException.class, () -> authService.register(req));
        verify(userRepository, never()).save(any(User.class));
    }

    @Test
    @DisplayName("Unit Test: Restaurant Owner registration rejected without valid partner key")
    void testRegister_OwnerWithoutKey_ThrowsException() {
        RegisterRequest req = new RegisterRequest("chef@cravedash.com", "Pass123", "Chef", Role.RESTAURANT_OWNER, "WRONG_KEY");
        when(userRepository.existsByEmail("chef@cravedash.com")).thenReturn(false);

        assertThrows(IllegalArgumentException.class, () -> authService.register(req));
        verify(userRepository, never()).save(any(User.class));
    }

    @Test
    @DisplayName("Unit Test: Successful login verifies BCrypt password and issues JWT")
    void testLogin_Success() {
        LoginRequest req = new LoginRequest("customer@cravedash.com", "customer123");
        User user = new User("customer@cravedash.com", "encoded_hash", "Rahul", Role.CUSTOMER);
        user.setId(1L);

        when(userRepository.findByEmail("customer@cravedash.com")).thenReturn(Optional.of(user));
        when(passwordEncoder.matches("customer123", "encoded_hash")).thenReturn(true);

        AuthResponse res = authService.login(req);

        assertNotNull(res);
        assertNotNull(res.getToken());
        assertTrue(jwtUtils.validateToken(res.getToken()));
        assertEquals("customer@cravedash.com", res.getEmail());
    }

    @Test
    @DisplayName("Unit Test: Login fails with invalid password")
    void testLogin_WrongPassword_ThrowsException() {
        LoginRequest req = new LoginRequest("customer@cravedash.com", "wrong_pass");
        User user = new User("customer@cravedash.com", "encoded_hash", "Rahul", Role.CUSTOMER);

        when(userRepository.findByEmail("customer@cravedash.com")).thenReturn(Optional.of(user));
        when(passwordEncoder.matches("wrong_pass", "encoded_hash")).thenReturn(false);

        assertThrows(IllegalArgumentException.class, () -> authService.login(req));
    }

    @Test
    @DisplayName("Unit Test: Forgot password retrieves password for registered user")
    void testForgotPassword_Success() {
        User user = new User("customer@cravedash.com", "hash", "Rahul", Role.CUSTOMER);
        user.setPasswordHint("customer123");
        when(userRepository.findByEmail("customer@cravedash.com")).thenReturn(Optional.of(user));

        String recovered = authService.forgotPassword("customer@cravedash.com");
        assertEquals("customer123", recovered);
    }

    @Test
    @DisplayName("Unit Test: Forgot password throws exception for unknown email")
    void testForgotPassword_UnknownEmail_ThrowsException() {
        when(userRepository.findByEmail("unknown@cravedash.com")).thenReturn(Optional.empty());

        assertThrows(IllegalArgumentException.class, () -> authService.forgotPassword("unknown@cravedash.com"));
    }
}
